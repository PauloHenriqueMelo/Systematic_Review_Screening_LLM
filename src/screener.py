#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Main screening module for systematic review article screening using LLMs.
"""

import os
import re
import json
import sys
import requests
from .utils import strip_html, find_col, save_results


class SystematicReviewScreener:
    """
    A screener that uses LLM models to evaluate articles against eligibility criteria.
    """

    def __init__(self, config):
        """
        Initialize the screener with a configuration.

        Args:
            config: dict containing configuration parameters
        """
        self.config = config
        self.ollama_host = config.get("ollama_host", os.getenv("OLLAMA_HOST", "http://localhost:11434"))
        self.model = config.get("model", os.getenv("MODEL", "gpt-oss:20b"))
        self.timeout = config.get("timeout", 120)
        self.system_prompt = config.get("system_prompt", "")

    def ollama_chat(self, messages):
        """
        Send a chat request to Ollama API.

        Args:
            messages: list of message dicts with 'role' and 'content'

        Returns:
            The model's response content as a string
        """
        r = requests.post(
            f"{self.ollama_host}/api/chat",
            json={"model": self.model, "messages": messages, "stream": False},
            timeout=self.timeout
        )
        r.raise_for_status()
        data = r.json()
        return data["message"]["content"].strip()

    def parse_json(self, txt):
        """
        Parse the model's JSON response to extract decision and reason.

        Args:
            txt: response text from the model

        Returns:
            tuple of (decision: int, reason: str)

        Raises:
            ValueError: if the response cannot be parsed
        """
        try:
            js = json.loads(txt)
            d = js.get("decision")
            r = js.get("reason", "")
            if isinstance(d, bool):
                d = int(d)
            if d in (0, 1):
                return int(d), r.strip()
        except Exception:
            pass

        # soft regex fallback
        m = re.search(r'"decision"\s*:\s*(\d)', txt)
        m2 = re.search(r'"reason"\s*:\s*"(.*?)"', txt, flags=re.S)
        if m:
            d = int(m.group(1))
            reason = m2.group(1).strip() if m2 else txt
            return d, reason

        raise ValueError(f"Invalid output: {txt}")

    def call_model(self, title, abstract):
        """
        Call the LLM model to make a screening decision.

        Args:
            title: article title
            abstract: article abstract

        Returns:
            tuple of ((decision, reason), raw_output)
        """
        msg = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": f"TITLE: {title}\nABSTRACT: {abstract}\n\nReturn only JSON."}
        ]
        out = self.ollama_chat(msg)
        try:
            return self.parse_json(out), out
        except Exception:
            # fallback minimal re-ask
            msg[-1]["content"] = f"TITLE: {title}\nABSTRACT: {abstract}\nReturn JSON like {{'decision':0/1,'reason':'short reason'}}"
            out = self.ollama_chat(msg)
            return self.parse_json(out), out

    def screen_articles(self, df, title_col=None, abstract_col=None, id_col=None, decision_col=None):
        """
        Screen all articles in a DataFrame.

        Args:
            df: pandas DataFrame containing articles
            title_col: name of title column (will auto-detect if None)
            abstract_col: name of abstract column (will auto-detect if None)
            id_col: name of ID column (will auto-detect if None)
            decision_col: name of existing decision column (will auto-detect if None)

        Returns:
            list of result dictionaries
        """
        # Auto-detect columns if not provided
        if title_col is None:
            title_col = find_col(df, ["Title", "title", "TITLE"])
        if abstract_col is None:
            abstract_col = find_col(df, ["Abstract", "abstract", "ABSTRACT"])
        if id_col is None:
            id_col = find_col(df, ["ID", "id", "Id", "Identifier"])
        if decision_col is None:
            decision_col = find_col(df, ["Decision", "Original Decision", "decision", "original_decision"])

        if title_col is None or abstract_col is None:
            sys.exit("❌ Missing title/abstract columns in the data")

        results = []
        total = len(df)
        print(f"🔎 Processing {total} rows using {self.model}")
        print(f"📡 Ollama host: {self.ollama_host}")

        for i, row in df.iterrows():
            title = strip_html(row.get(title_col, ""))
            abstract = strip_html(row.get(abstract_col, ""))

            if not (title or abstract):
                ai_d, ai_r, raw = 0, "Empty title/abstract", "EMPTY"
            else:
                (ai_d, ai_r), raw = self.call_model(title, abstract)

            # Compare with original decision if available
            orig_val = row.get(decision_col, "") if decision_col else ""
            orig_norm = None
            if decision_col and str(orig_val).strip()[:1] in ("0", "1"):
                orig_norm = int(str(orig_val).strip()[0])

            differs = (ai_d != orig_norm) if orig_norm in (0, 1) else None

            # Print progress
            short = (title[:60] + "…") if len(title) > 60 else title
            status = "✓" if ai_d == 1 else "✗"
            print(f"[{i+1:04d}/{total}] {status} {ai_d} | {ai_r[:50]}... | {short}")

            results.append({
                "Title": title,
                "Abstract": abstract,
                "ID": row.get(id_col, "") if id_col else "",
                "AI_decision": ai_d,
                "Original_Decision": orig_val,
                "AI_reasoning": ai_r,
                "Differs_from_Original": differs,
                "Raw_Output": raw
            })

        return results

    def run(self, input_source, output_path, source_type="csv", **kwargs):
        """
        Run the complete screening process.

        Args:
            input_source: path to input file or URL
            output_path: path to save output CSV
            source_type: "csv", "excel", or "url"
            **kwargs: additional arguments passed to screen_articles

        Returns:
            path to the output file
        """
        print(f"📂 Loading data from: {input_source}")

        # Load data based on source type
        if source_type == "csv":
            from .utils import load_data_from_csv
            df = load_data_from_csv(input_source)
        elif source_type == "excel":
            from .utils import load_data_from_excel
            sheet_name = kwargs.pop("sheet_name", 0)
            df = load_data_from_excel(input_source, sheet_name=sheet_name)
        elif source_type == "url":
            from .utils import load_data_from_url
            df = load_data_from_url(input_source)
        else:
            raise ValueError(f"Unknown source_type: {source_type}")

        print(f"✅ Loaded {len(df)} articles")

        # Screen articles
        results = self.screen_articles(df, **kwargs)

        # Save results
        output_file = save_results(results, output_path)
        print(f"\n✅ Saved results to: {output_file}")

        # Print summary
        included = sum(1 for r in results if r["AI_decision"] == 1)
        excluded = sum(1 for r in results if r["AI_decision"] == 0)
        print(f"\n📊 Summary:")
        print(f"   Total: {len(results)}")
        print(f"   Included: {included} ({included/len(results)*100:.1f}%)")
        print(f"   Excluded: {excluded} ({excluded/len(results)*100:.1f}%)")

        if any(r.get("Differs_from_Original") is not None for r in results):
            differs_count = sum(1 for r in results if r.get("Differs_from_Original") is True)
            print(f"   Differs from original: {differs_count}")

        return output_file
