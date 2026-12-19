# Test checklist for the Windows build

Run these checks on the target laptop before relying on voice authentication:

1. Install and launch the built installer as a standard user.
2. Enroll the owner's voice with a quiet room and the same microphone used later.
3. Confirm that ordinary Persian phrases and English phrases from the owner are accepted.
4. Ask a second person to say the same phrases; their voice should be rejected.
5. Play a recording of the owner's voice through a nearby speaker; expect that basic speaker similarity may accept it. This demonstrates why this is not a high-security biometric lock.
6. Test start/stop and confirm the microphone indicator changes state.
7. Disable network after models have downloaded; verify ASR and TTS still work.
8. Test safe operations before testing shutdown/restart. Confirm they require the spoken confirmation phrase.
9. Verify audio output, microphone selection, volume and Persian TTS pronunciation on the actual laptop.
10. Check `%LOCALAPPDATA%\\AtlasAssistant\\logs\\atlas.log` for runtime errors.
