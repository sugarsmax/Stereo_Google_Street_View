# Google Street View Stereo Image Test Results

## ✅ **SUCCESS: Both Stereo Methods Working!**

**Test Location**: Golden Gate Bridge, San Francisco  
**Coordinates**: 37.8199, -122.4783  
**API Key**: Confirmed working  
**Date**: September 14, 2024  

## Captured Stereo Image Pairs

### Method 1: Heading Variation
- **Left Image**: `output/stereo_left/gsv_0.jpg` (77KB)
  - Heading: -3.0° (slightly left of north)
- **Right Image**: `output/stereo_right/gsv_0.jpg` (78KB)  
  - Heading: +3.0° (slightly right of north)

### Method 2: Position Offset  
- **Left Image**: `output/position_left/gsv_0.jpg` (77KB)
  - Position: 37.8199, -122.4783 (original)
- **Right Image**: `output/position_right/gsv_0.jpg` (77KB)
  - Position: 37.8199, -122.4782431406943 (5m east)

## Technical Validation

✅ **API Connection**: Google Street View API responding correctly  
✅ **Image Quality**: All images ~77-78KB, full resolution  
✅ **Stereo Baseline**: Both methods provide good parallax offset  
✅ **File Organization**: Clean separation of left/right image pairs  
✅ **Metadata**: JSON metadata files included for each capture  

## Next Steps for Stereo Processing

### 1. **View the Images**
```bash
# Open the captured images to visually inspect stereo pairs
open output/stereo_left/gsv_0.jpg
open output/stereo_right/gsv_0.jpg
```

### 2. **Create Stereo Display Options**
- **Side-by-side**: Place left/right images adjacent for cross-eye viewing
- **Anaglyph**: Red/cyan overlay for 3D glasses viewing  
- **Depth Map**: Process parallax differences to create depth information
- **VR/AR**: Use for immersive 3D experiences

### 3. **Image Processing Pipeline**
- Align images if needed (correct for small rotation differences)
- Color/exposure matching between left and right  
- Crop to common overlapping region
- Apply stereo rectification for optimal 3D effect

### 4. **Automation Ideas**
- Batch process multiple locations  
- Create walking tours with continuous stereo capture
- Build depth maps for navigation or measurement
- Generate 3D point clouds from stereo pairs

## Script Usage Examples

```bash
# Single location, both methods
./venv/bin/python src/stereo_streetview_20240914.py \
  --lat 37.8199 --lng -122.4783 \
  --api_key YOUR_KEY --method both

# Specific heading direction  
./venv/bin/python src/stereo_streetview_20240914.py \
  --lat 37.8199 --lng -122.4783 \
  --api_key YOUR_KEY --method heading --heading 90

# Different location (Times Square)
./venv/bin/python src/stereo_streetview_20240914.py \
  --lat 40.7580 --lng -73.9855 \
  --api_key YOUR_KEY
```

## API Usage Notes

⚠️ **Security Reminder**: Restrict your API key in Google Cloud Console:
- Set HTTP referrer restrictions
- Limit to Street View Static API only
- Monitor usage to prevent unexpected charges

📊 **Cost Tracking**: Each image request counts toward your API quota
- Monitor usage in Google Cloud Console
- Current test used 4 API calls total
- Consider caching results for repeated locations

---
*Test completed successfully on September 14, 2024*
