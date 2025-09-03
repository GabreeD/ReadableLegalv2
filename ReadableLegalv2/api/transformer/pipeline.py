from transformers import pipeline
summarizer = pipeline("text2text-generation", model="google/flan-t5-base")

class Pipeline():
    pipeline_bill_text=""
    def __init__(self,bill_text):
        self.bill_text=bill_text

    def analyze_data(self):
        billDatas = {}
        print("BEFORE ANALYZE")
        print(self.bill_text[:512])
        try:
            # neutral_prompt = f"Summarize this legislative bill factually:\n\n{self.bill_text[:512]}"
            liberal_prompt = f"As a liberal analyst, number this bill's implications for 1. healthcare, 2. social justice, and 3. individual rights:\n\n{self.bill_text[:512]}"
            conservative_prompt = f"As a conservative analyst, number this bill's implications for the 1. economy, 2. national values, and  3.constitutional principles:\n\n{self.bill_text[:512]}"

            # billDatas["final_summary"] = summarizer(neutral_prompt, max_new_tokens=512)[0]["generated_text"]
            billDatas["liberal_summary"] = summarizer(liberal_prompt, max_new_tokens=512)[0]["generated_text"]
            billDatas["conservative_summary"] = summarizer(conservative_prompt, max_new_tokens=512)[0]["generated_text"]
            print("AFTER ANALYZE")

        except Exception as e:
            input(f"Summary failed: {str(e)}")

        print(billDatas)
        return billDatas