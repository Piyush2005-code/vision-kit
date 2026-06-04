import argparse
import os
from utils import


def parse_args():
    parser = argparse.ArgumentParser(description = "A command line utility to Train, Inference, Benchmark and Deploy Deep Learning based Computer Vision Models")
   
    # Mode of usage
    parser.add_argument("mode", required = True, choices = ["train", "infer", "bench", "deploy"], help = "Enter the mode of usage for the CLI tool")

    # Model to be used
    parser.add_argument("--model", required = True, help = "Model name to be used")
    
    # Use the flag to print the verbose output of the real procedure
    parser.add_argument("--verbose", "-v", action = "store_true", help = "This flag is used when you want to get detailed step-by-step logs of the exact execution of procedure")

    # Dataset path flag
    parser.add_argument("--dataset-path", default = "dataset/static", help = "Enter the dataset path for the execution of the required action")

    # Weights path flag 
    parser.add_argument("--weights", "-w", required = True, help = "Enter the path of the weights to be used for specified action")

    # Epochs number flag
    parser.add_argument("--epochs", help = "Number of epochs to train for on the dataset")

    # Batch size for training part only
    parser.add_argument("--batch-size", help = "Batch Deep Learning Based CompuDeep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision Models Deep Learning Based Computer Vision ModelsDeep Learning Based Computer Vision ModelsDeep Learning Based Computer Vision ModelsDeep Learning Based Computer Vision ModelsDeep Learning Based Computer Vision ModelsDeep Learning Based Computer Vision Models      ter Vision Models Size for the Training Dataloader")

    # More arguments to be added if required.


    return parser.parse_args()


# Training function used to start the model training.
def train(args):
    print(f"Training the model of {args.model} on the dataset {args.dataset-path if args.dataset-path else "None"} with {args.epochs if args.epochs else "Not specifief..."}")


# Inference function to start the inference pipeline on whatever camera hardware or dataset is currently being used.
def infer(args):
    print(f"Started the inference of {args.model} on camera mode: 0 ...")


# Benchmark function to benchmark the Computer vision model using the basic infernce metrics and definitions of all the other inference metrics
def benchmark(args):
    print(f"Started the benchmark of {args.model} on all benchmarks...")


# Deployment function aimed at compiling and building the model images in order to use for deployment
def deployment(args):
    print(f"Starting the deplyment of {args.model}...")





def main():
    args = parse_args()
    
    if(args.mode == "train")
        train(args)

    elif(args.mode == "infer")
        infer(args)

    elif(args.mode == "bench")
        benchmark(args)

    elif(args.mode == "deploy")
        deployment(args)
