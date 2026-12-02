import asyncio
import json
import os
import sys
import edge_tts

async def generate_speech(
    text: str,
    voice: str = "en-US-ChristopherNeural",
    output_audio: str = "voiceover.mp3",
    output_json: str = "timestamps.json"
):
    """
    Synthesizes speech with frame-accurate word-level timestamps using edge-tts.
    """
    communicate = edge_tts.Communicate(text, voice, boundary="WordBoundary")
    words = []
    
    with open(output_audio, "wb") as f_audio:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                f_audio.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                offset_sec = chunk["offset"] / 10_000_000.0
                duration_sec = chunk["duration"] / 10_000_000.0
                words.append({
                    "word": chunk["text"],
                    "start": round(offset_sec, 3),
                    "end": round(offset_sec + duration_sec, 3),
                    "duration": round(duration_sec, 3)
                })
                
    total_duration = words[-1]["end"] if words else 0.0
    result_data = {
        "text": text,
        "voice": voice,
        "total_duration": total_duration,
        "word_count": len(words),
        "words": words
    }
    
    with open(output_json, "w", encoding="utf-8") as f_json:
        json.dump(result_data, f_json, indent=2)
        
    print(f"[OK] Generated audio: {output_audio} ({total_duration}s)")
    print(f"[OK] Captured {len(words)} word-level timestamps: {output_json}")
    return result_data

if __name__ == "__main__":
    txt = sys.argv[1] if len(sys.argv) > 1 else "Scientists at MIT have just discovered an unexplained repeating signal from deep space."
    vc = sys.argv[2] if len(sys.argv) > 2 else "en-US-ChristopherNeural"
    asyncio.run(generate_speech(txt, vc))
