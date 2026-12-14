# Assets — PRJ-001

This folder is a placeholder, per the canonical project layout in the AI
Story Studio specification (section 6.2).

AI Story Studio produces **planning text and prompts only**: screenplay,
scene/shot breakdowns, storyboard frame descriptions, image/video
prompts, and audio direction. It does not render or store image, audio,
or video files itself.

No binary assets are included in this sample project. If a user runs the
produced image/video prompts (in `../production/`) through a connected or
external generation tool, the resulting files would be saved here by the
user — this plugin does not generate or fetch them automatically, and
never claims to have done so unless a connected tool in the conversation
actually returned a result.
