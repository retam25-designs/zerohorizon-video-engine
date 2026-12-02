import numpy as np
import scipy.signal as signal
import scipy.io.wavfile as wavfile
import os

def generate_dark_ambient_track(
    duration_sec,
    output_wav_path,
    sr=44100,
    swell_times=None, # list of timestamps (seconds) where chapter transitions occur
    swell_duration=2.5,
    is_short=False
):
    """
    Generates a broadcast-quality, warm, soothing cinematic dark-ambient synth pad.
    Kurzgesagt / Fern / Lemmino calm mystery aesthetic:
    - D-minor 9th & Bb-major 7th analog pads with subtle detune & drift
    - Gentle heartbeat pulse (50 BPM)
    - Sub-bass space drone (pink noise lowpass at 90Hz)
    - Smooth harmonic swells at chapter boundaries
    """
    print(f"Generating {'Shorts' if is_short else 'Documentary'} Ambient Music ({duration_sec:.1f}s)...")
    num_samples = int(duration_sec * sr)
    t = np.linspace(0, duration_sec, num_samples, endpoint=False)
    
    if is_short:
        # Cyber-mystery ambient bed: low-end pulse, dark minor 9th tension, subtle digital drift
        # Root notes: C2 (65.4Hz), Eb2 (77.8Hz), G2 (98.0Hz), Bb2 (116.5Hz), D3 (146.8Hz)
        pad_notes = [65.41, 77.78, 97.99, 116.54, 146.83]
        left_pad = np.zeros(num_samples)
        right_pad = np.zeros(num_samples)
        
        for freq in pad_notes:
            for detune, amp in [(-0.003, 0.3), (0.0, 0.4), (0.003, 0.3)]:
                f = freq * (1.0 + detune)
                phase_l = 2 * np.pi * f * t
                phase_r = 2 * np.pi * f * t + 0.5
                left_pad += amp * np.sin(phase_l)
                right_pad += amp * np.sin(phase_r)
                
        # Warm analog filter (lowpass at 650 Hz)
        sos = signal.butter(4, 650, btype='low', fs=sr, output='sos')
        left_pad = signal.sosfilt(sos, left_pad)
        right_pad = signal.sosfilt(sos, right_pad)
        
        # Low-end rhythmic pulse (115 BPM = 0.5217s period)
        pulse_period = 60.0 / 115.0
        pulse_phase = (t % pulse_period) / pulse_period
        # Smooth pulse envelope
        pulse_env = np.exp(-pulse_phase * 6.0)
        pulse_sine = np.sin(2 * np.pi * 52.0 * t) * pulse_env * 0.45
        
        # Sub-bass space drone (pink noise lowpass at 90 Hz)
        noise = np.random.randn(num_samples)
        sos_drone = signal.butter(4, 90, btype='low', fs=sr, output='sos')
        drone = signal.sosfilt(sos_drone, noise) * 0.15
        
        left_total = left_pad * 0.35 + pulse_sine * 0.4 + drone * 0.25
        right_total = right_pad * 0.35 + pulse_sine * 0.4 + drone * 0.25
        
    else:
        # 16:9 Documentary: D-minor 9th <-> Bb-major 7th analog pads with heartbeat pulse
        # Chord 1: Dm9 [D2, A2, D3, F3, A3, C4, E4]
        chord_dm9 = [73.42, 110.00, 146.83, 174.61, 220.00, 261.63, 329.63]
        # Chord 2: Bbmaj7 [Bb1, F2, Bb2, D3, F3, A3, C4]
        chord_bbmaj7 = [58.27, 87.31, 116.54, 146.83, 174.61, 220.00, 261.63]
        
        # Slow morphing cycle (18 seconds per chord)
        chord_cycle = 36.0
        cycle_pos = (t % chord_cycle) / chord_cycle
        # Weight for Dm9 vs Bbmaj7
        w_dm9 = 0.5 * (1.0 + np.cos(2 * np.pi * cycle_pos))
        w_bb = 1.0 - w_dm9
        
        left_pad = np.zeros(num_samples)
        right_pad = np.zeros(num_samples)
        
        # Generate Dm9 pad
        for freq in chord_dm9:
            for detune, amp in [(-0.002, 0.25), (0.0, 0.5), (0.002, 0.25)]:
                f = freq * (1.0 + detune)
                phase_l = 2 * np.pi * f * t
                phase_r = 2 * np.pi * f * t + 0.7
                # Warm triangle-saw wave
                osc_l = 0.7 * np.sin(phase_l) + 0.3 * signal.sawtooth(phase_l, width=0.5)
                osc_r = 0.7 * np.sin(phase_r) + 0.3 * signal.sawtooth(phase_r, width=0.5)
                left_pad += amp * osc_l * w_dm9
                right_pad += amp * osc_r * w_dm9
                
        # Generate Bbmaj7 pad
        for freq in chord_bbmaj7:
            for detune, amp in [(-0.002, 0.25), (0.0, 0.5), (0.002, 0.25)]:
                f = freq * (1.0 + detune)
                phase_l = 2 * np.pi * f * t
                phase_r = 2 * np.pi * f * t + 0.7
                osc_l = 0.7 * np.sin(phase_l) + 0.3 * signal.sawtooth(phase_l, width=0.5)
                osc_r = 0.7 * np.sin(phase_r) + 0.3 * signal.sawtooth(phase_r, width=0.5)
                left_pad += amp * osc_l * w_bb
                right_pad += amp * osc_r * w_bb
                
        # Lowpass filter at 750 Hz
        sos_pad = signal.butter(4, 750, btype='low', fs=sr, output='sos')
        left_pad = signal.sosfilt(sos_pad, left_pad)
        right_pad = signal.sosfilt(sos_pad, right_pad)
        
        # Heartbeat pulse (50 BPM = 1.20s period)
        # Two gentle thuds ("lub-dub")
        beat_period = 1.20
        beat_pos = (t % beat_period)
        # Thud 1 at 0.0s
        env1 = np.exp(-beat_pos / 0.12) * (beat_pos < 0.45)
        # Thud 2 at 0.28s
        beat_pos2 = np.maximum(0, beat_pos - 0.28)
        env2 = np.exp(-beat_pos2 / 0.10) * (beat_pos >= 0.28) * (beat_pos < 0.65) * 0.7
        heartbeat_env = env1 + env2
        heartbeat_tone = np.sin(2 * np.pi * 48.0 * t) * heartbeat_env * 0.32
        
        # Sub-bass space drone (pink noise lowpass at 90 Hz ducked to -24 dB)
        noise = np.random.randn(num_samples)
        sos_drone = signal.butter(4, 90, btype='low', fs=sr, output='sos')
        drone = signal.sosfilt(sos_drone, noise) * 0.18
        
        # Harmonic swell modulation during chapter transitions
        swell_mod = np.ones(num_samples)
        if swell_times:
            for st in swell_times:
                # Gaussian swell centered at st
                swell = np.exp(-0.5 * ((t - st) / (swell_duration * 0.5)) ** 2)
                swell_mod += swell * 0.65  # +4 dB swell
                
        left_pad = left_pad * swell_mod
        right_pad = right_pad * swell_mod
        
        left_total = left_pad * 0.40 + heartbeat_tone + drone
        right_total = right_pad * 0.40 + heartbeat_tone + drone
        
    # Smooth fade-in and fade-out
    fade_len = int(1.5 * sr)
    fade_in = np.linspace(0, 1, fade_len)
    fade_out = np.linspace(1, 0, fade_len)
    left_total[:fade_len] *= fade_in
    right_total[:fade_len] *= fade_in
    left_total[-fade_len:] *= fade_out
    right_total[-fade_len:] *= fade_out
    
    # Peak normalization to -3 dB
    stereo = np.column_stack([left_total, right_total])
    peak = np.max(np.abs(stereo))
    if peak > 0:
        stereo = stereo / peak * 0.707  # -3 dB peak
        
    # Export using scipy.io.wavfile (native, no external soundfile needed)
    import scipy.io.wavfile as wavfile
    wavfile.write(output_wav_path, sr, (stereo * 32767).astype(np.int16))
    print(f" -> Ambient music saved to: {output_wav_path}")
    return output_wav_path

if __name__ == "__main__":
    generate_dark_ambient_track(45.0, "output/ambient_shorts_test.wav", is_short=True)
