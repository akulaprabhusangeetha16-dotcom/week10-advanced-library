from src.my_advanced_lib.core.generators import DataPipeline


pipeline = DataPipeline()
pipeline.add_processor(lambda x: {**x, "a": x["a"] * 10})

data = [{"a": 1}, {"a": 2}]

for item in pipeline.process(iter(data)):
    print(item)