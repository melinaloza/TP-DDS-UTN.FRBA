########## Purpose
# Downloads the AI models needed for this project.
# The default download directory is the project's directory.

from huggingface_hub import snapshot_download
import globals


# Downloads the actual project
# models_dir: if you want to specify a directory, by default is the project's directory
def download_models(models_dir = globals.MODELS_DIR):

    # Creates the directory if it doesn't exist
    models_dir.mkdir(parents=True, exist_ok=True)

    for model_name, repo_id in globals.MODELS_REPOSITORIES.items():
        model_dir = models_dir / model_name

        print(f"\nDownloading {model_name}...")

        # Downloads the model
        snapshot_download(
            repo_id=repo_id,
            local_dir=model_dir,
        )

        print(f"Downloaded to: {model_dir}")

    print("\nAll models downloaded successfully!")

# It executes download_models if the file is being executed directly,
# otherwise it'll work as a library when imported and doesn't execute anything by force.
if __name__ == "__main__":
    download_models()