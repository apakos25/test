# Core size & LTO optimizations
target = "template_release"
debug_symbols = "no"
optimize = "size"
size_extra = "yes"
lto = "full"

# Strip 3D & heavy unused subsystems
disable_3d = "yes"
disable_advanced_gui = "no"  # Set to "yes" ONLY if you don't use RichTextLabel, Tree, GraphEdit, or CodeEdit
deprecated = "no"
minizip = "yes"              # Keep "yes" for standard .pck / ZIP support

# Disable heavy optional modules (keep modules you actively use)
module_openxr_enabled = "no"
module_webxr_enabled = "no"
module_webrtc_enabled = "no"
module_websocket_enabled = "no"
module_enet_enabled = "no"
module_multiplayer_enabled = "no"
module_navigation_2d_enabled = "no"
module_navigation_3d_enabled = "no"
module_csg_enabled = "no"
module_gridmap_enabled = "no"
module_meshoptimizer_enabled = "no"
module_vhacd_enabled = "no"
module_xatlas_unwrap_enabled = "no"
module_text_server_adv_enabled = "no"
module_text_server_fb_enabled = "yes"  # Lightweight fallback text server (supports Latin/Cyrillic/basic scripts)
module_gltf_enabled = "no"
module_fbx_enabled = "no"
module_basis_universal_enabled = "no"
module_astcenc_enabled = "no"
module_etcpak_enabled = "no"
module_bcdec_enabled = "no"
module_cvtt_enabled = "no"
module_tinyexr_enabled = "no"
module_hdr_enabled = "no"
module_tga_enabled = "no"
module_dds_enabled = "no"
module_webp_enabled = "no"
module_theora_enabled = "no"
module_vorbis_enabled = "no"
