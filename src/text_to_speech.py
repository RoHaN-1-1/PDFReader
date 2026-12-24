import os
from gtts import gTTS


def generate_audio(text, output_path, language="en"):
    """Convert text into an MP3 audio file."""

    try:
        tts = gTTS(
            text=text,
            lang=language,
            slow=False
        )

        tts.save(output_path)

        return True

    except Exception as error:
        print(f"Audio generation error: {error}")
        return False


def convert_pages(pages, output_folder, language="en"):
    """Generate one audio file for each page."""

    os.makedirs(output_folder, exist_ok=True)

    total_pages = len(pages)
    successful_pages = 0

    for page in pages:

        page_number = page["page"]
        text = page["text"]

        if not text.strip():
            print(f"Skipping page {page_number}: No text found")
            continue

        filename = f"page_{page_number:03d}.mp3"

        output_path = os.path.join(
            output_folder,
            filename
        )

        print(
            f"Generating audio for page "
            f"{page_number}/{total_pages}..."
        )

        success = generate_audio(
            text,
            output_path,
            language
        )

        if success:
            successful_pages += 1
            print(f"Saved: {filename}")

    print(
        f"\nSuccessfully generated "
        f"{successful_pages}/{total_pages} audio files."
    )