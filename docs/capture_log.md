# Google Street View Stereo Capture Log

## Capture Session: September 14, 2024

### 🎯 **Current Active View**: Crissy Field
**Location:** Crissy Field, San Francisco  
**Coordinates:** 37.8027, -122.4661  
**Heading:** 350° (North-Northwest toward Golden Gate Bridge)  
**Method:** Position Offset (5m lateral movement)  
**Status:** ✅ Successfully captured and displayed in HTML viewer  

---

### 📋 **Capture History**

#### Capture 1: Golden Gate Bridge Direct View
- **Time:** ~22:01 PDT
- **Location:** Golden Gate Bridge area
- **Coordinates:** 37.8199, -122.4783
- **Methods Tested:** Both heading variation and position offset
- **Result:** ✅ Successful stereo pairs captured
- **File Size:** ~77-78KB per image

#### Capture 2: Crissy Field View (Current)
- **Time:** ~22:06 PDT  
- **Location:** Crissy Field (Golden Gate Bridge viewpoint)
- **Coordinates:** 37.8027, -122.4661
- **Heading:** 350° (toward bridge)
- **Method:** Position offset only
- **Result:** ✅ Excellent stereo depth perception
- **File Size:** ~58KB per image

---

### 📊 **Quality Assessment**

**Position Offset Method Performance:**
- ✅ **Excellent depth perception** on Golden Gate Bridge structure
- ✅ **Clear parallax separation** between foreground/background elements
- ✅ **Natural stereo baseline** (5m matches human interpupillary distance scaled up)
- ✅ **Good image quality** from Crissy Field vantage point

**User Feedback:** "Position offset works great" ✅

---

### 🎯 **Current Files**

**Active Stereo Images:**
- `output/position_left/gsv_0.jpg` - Left eye (Crissy Field view)
- `output/position_right/gsv_0.jpg` - Right eye (5m east offset)

**HTML Viewer:**
- `stereo_viewer_parallel_20240914.html` - Updated for Crissy Field location

**Archive Images:**
- `output/stereo_left/gsv_0.jpg` - Heading method left (original bridge location)  
- `output/stereo_right/gsv_0.jpg` - Heading method right (original bridge location)

---

### 🔧 **Technical Settings Used**

**API Parameters:**
- **API Key:** YOUR_API_KEY_HERE
- **Image Size:** 640x640 pixels (API maximum)
- **Field of View:** 90° (default)
- **Pitch:** 0° (level horizon)

**Stereo Parameters:**
- **Baseline Distance:** 5.0 meters
- **Calculation:** Longitude offset = offset_meters / (111320 * cos(latitude))
- **Actual Offset:** -122.4661 → -122.4660431539382

---

### 🎭 **Next Capture Suggestions**

**Great Locations for Position Offset Method:**
- Baker Beach (Golden Gate Bridge from south)
- Lands End (dramatic coastal views)
- Lombard Street (famous curved street depth)
- Fisherman's Wharf (pier structures with depth)
- Twin Peaks (city panorama with layers)

**Optimal Parameters:**
- Keep 5m baseline for distant landmarks
- Use 2-3m baseline for closer urban scenes  
- Heading toward interesting architectural features
- Avoid areas with limited Street View coverage

---
*Updated: September 14, 2024 22:06 PDT*

