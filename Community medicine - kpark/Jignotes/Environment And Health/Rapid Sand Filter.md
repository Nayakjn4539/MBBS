---
status: pending
tags: []
subject: Community medicine - kpark
topic: Environment And Health
up: 144.2
Date: 2026-07-13
Time: 22:43
video link:
---
# Rapid Sand Filter (Mechanical Filter)

**Rapid sand filters** (or mechanical filters) are highly efficient systems used for the purification of water on a large scale, especially when dealing directly with raw, turbid, or polluted surface water. They were first installed in 1885 and are widely used in urban and industrial water supply systems. 

### Types of Rapid Sand Filters
There are two main types of rapid sand filters:
1. **Gravity type:** e.g., Paterson's filter
2. **Pressure type:** e.g., Candy's filter

---

### Steps in Purification

The purification of water by a rapid sand filter involves a sequence of highly controlled stages. 

**Mnemonic to remember the steps:** **C**ats **R**eally **F**ear **S**ome **F**ish
*   **C**oagulation
*   **R**apid Mixing
*   **F**ear (Flocculation)
*   **S**ome (Sedimentation)
*   **F**iltration

**1. Coagulation:**
Raw water is treated with a chemical coagulant, usually **alum** (aluminium sulphate). 
*   **Dose:** 5 to 40 mg/litre, depending on the water's turbidity, colour, pH, and temperature.

**2. Rapid Mixing:**
The alum-treated water is subjected to violent agitation in a *mixing chamber* for a few minutes. This allows for a quick and thorough dissemination of alum throughout the bulk of the water.

**3. Flocculation:**
The water undergoes slow and gentle stirring in a *flocculation chamber* for about 30 minutes. 
*   Mechanical flocculators (rotating paddles at 2 to 4 rpm) are widely used. 
*   This gentle stirring results in the formation of a thick, copious, white flocculant precipitate known as **aluminium hydroxide**.

**4. Sedimentation:**
The coagulated water is led into *sedimentation tanks* where it is detained for **2 to 6 hours**. 
*   At least 95% of the flocculent precipitate (along with impurities and bacteria) settles down at the bottom as sludge. 
*   The sludge is removed periodically without disturbing the tank's operation.

**5. Filtration:**
The partly clarified water is finally subjected to rapid sand filtration in the filter beds.

---

### Anatomy of the Filter Bed

Each unit of the filter bed covers a surface area of about 80 to 90 square metres (about 900 sq feet). The structural components from top to bottom are:
*   **Supernatant Water:** Depth of the water on top of the sand bed is **1.0 to 1.5 metres**.
*   **Sand Bed (Filtering Medium):** The depth of the sand bed is about **1 metre**. The *effective size* of the sand particles is **0.4 to 0.7 mm**.
*   **Gravel Support:** Below the sand bed is a layer of graded gravel **30 to 40 cm** deep, which supports the sand and allows filtered water to move freely.
*   **Under-drains:** Located at the bottom to collect the filtered water.

**Filtration Rate:**
The rate of filtration is extremely high: **5 to 15 cubic metres/sq.metre/hour** (or 4000 to 7500 litres/sq.m/hour). 

$$
\text{Filtration Rate} = 5 - 15 \text{ m}^3\text{/m}^2\text{/hr}
$$

---

### Mechanism of Action: The "Alum-Floc" Layer

Unlike the slow sand filter which relies heavily on a biological *Schmutzdecke* (vital layer), the rapid sand filter depends on an artificial **"alum-floc"** layer. 
*   As filtration proceeds, the alum-floc that was not removed during sedimentation is held back on the sand bed. 
*   It forms a *slimy layer* that adsorbs bacteria, oxidizes ammonia into nitrates, and purifies the water.

---

### Cleaning the Filter: Backwashing

As suspended impurities and bacteria are trapped, the filters become clogged and begin to lose their efficiency. This resistance is measured as the **"Loss of Head"**.
*   **Indicator for cleaning:** When the loss of head approaches **6 to 8 feet** (2 to 2.5 metres), filtration is stopped.
*   **Procedure:** The filter is cleaned by **Backwashing**—reversing the flow of water upwards through the sand bed. Compressed air may also be used to agitate the sand.
*   **Frequency & Duration:** Requires frequent washing (daily or weekly). The entire backwashing process is very quick, taking only about **15 minutes**.

---

### Comparison: Rapid Sand Filter vs. Slow Sand Filter

| Feature | Rapid Sand Filter | Slow Sand Filter |
| :--- | :--- | :--- |
| **Space required** | Occupies very little space | Occupies a large area |
| **Rate of filtration** | 200 million gallons/acre/day | 2 - 3 million gallons/acre/day |
| **Effective sand size** | 0.4 - 0.7 mm | 0.2 - 0.3 mm |
| **Preliminary treatment** | Chemical coagulation & sedimentation | Plain sedimentation |
| **Washing method** | **Back-washing** (takes 15 mins) | **Scraping** the sand bed |
| **Washing frequency** | Frequent (daily or weekly) | Infrequent (weeks or months) |
| **Loss of head allowed** | 6 - 8 feet | 4 feet |
| **Operation** | Highly skilled | Less skilled |
| **Removal of Bacteria** | 98 - 99% | 99.9 - 99.99% |
| **Removal of Colour** | Good | Fair |

---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
        nav += "** &emsp; | &emsp; **";

        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }

        nav += "**";
        dv.paragraph(nav);

    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
