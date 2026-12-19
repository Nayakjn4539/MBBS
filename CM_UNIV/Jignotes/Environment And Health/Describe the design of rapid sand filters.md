---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 471
---

# Describe the design of rapid sand filters

### **Rapid Sand Filters (Mechanical Filters)**

Rapid sand filters are extensively used in modern water purification plants to treat large volumes of water, especially surface water that tends to be highly turbid and polluted. 

There are two primary types of rapid sand filters:
1. **Gravity type** (e.g., Paterson's filter)
2. **Pressure type** (e.g., Candy's filter)

---

### **Steps Involved in Rapid Sand Filtration**
The purification process follows a highly structured sequence before the water even reaches the filter bed. 

**Mnemonic to remember the steps:** *“<u>C</u>razy <u>R</u>abbits <u>F</u>ly <u>S</u>o <u>F</u>ast”*
*   **<u>C</u>**oagulation
*   **<u>R</u>**apid Mixing
*   **<u>F</u>**locculation
*   **<u>S</u>**edimentation
*   **<u>F</u>**iltration

**1. Coagulation**
Raw water is treated with a chemical coagulant, usually **alum** (aluminium sulphate). The dose varies from **5 to 40 mg/litre** depending on the water's turbidity, colour, temperature, and pH value.

**2. Rapid Mixing**
The treated water undergoes violent agitation in a *mixing chamber* for a few minutes. This allows quick and thorough dissemination of the alum throughout the bulk of the water.

**3. Flocculation**
The water enters a *flocculation chamber* where it is subjected to slow and gentle stirring (using mechanical paddles rotating at 2 to 4 rpm) for about 30 minutes. This forms a thick, copious, white flocculant precipitate of aluminium hydroxide. 

**4. Sedimentation**
The coagulated water is detained in sedimentation tanks for **2–6 hours**. The heavy flocculent precipitate (along with impurities and bacteria) settles down at the bottom as sludge. At least 95% of the flocculent precipitate is removed here before the water enters the rapid sand filter.

**5. Filtration**
The partly clarified water is finally admitted into the rapid sand filter beds for final purification.

> [!warning] Diagram Alert
> Flow diagram of a Rapid Sand Filtration Plant showing the sequence of Coagulation, Mixing, Flocculation, Sedimentation, and Filtration

---

### **Design and Anatomy of the Filter Bed**
The filter bed is contained within an open box and consists of several highly specific layers:

*   **Surface Area:** Each unit has a surface area of about **80 to 90 $m^2$** (approx. 900 sq. feet).
*   **Supernatant Water:** The depth of water standing on top of the sand bed is **1.0 to 1.5 metres**.
*   **Sand Bed (Filtering Medium):** The sand depth is **1 metre**. The *effective size* of the sand particles is relatively coarse, ranging from **0.4 to 0.7 mm**.
*   **Gravel Support:** Below the sand bed lies a layer of graded gravel that is **30 to 40 cm** deep. It supports the sand bed and permits the filtered water to move freely towards the under-drains.
*   **Under-drainage System:** Perforated pipes at the bottom collect the filtered water.
*   **Rate of Filtration:** Rapid sand filters operate at an exceptionally high rate of **5 to 15 $m^3/m^2/hour$** (equivalent to 200 million gallons per acre per day - m.g.a.d).

> [!warning] Diagram Alert
> Sectional view of a Rapid Sand Filter Bed illustrating the supernatant water, coarse sand layer, gravel support, and under-drainage system

---

### **Filtration Mechanism & The "Alum-Floc" Layer**
Unlike slow sand filters that rely on a natural biological *zoogleal* layer, rapid sand filters depend on the **"alum-floc"** layer. 
*   The alum-floc that escaped sedimentation is held back on top of the sand bed.
*   It forms a slimy, gelatinous layer that adsorbs bacteria, oxidizes ammonia, and mechanically strains out remaining suspended impurities.

---

### **Cleaning Mechanism: Backwashing**
*   As filtration proceeds, the suspended impurities and bacteria progressively clog the filters. This builds up resistance, measured as **"loss of head"**. 
*   When the loss of head approaches **7 to 8 feet**, the filter begins to lose its efficiency, and filtration must be stopped.
*   **Procedure:** The filter is cleaned by **reversing the flow of water** through the sand bed—a process called *backwashing*. Compressed air may also be used to agitate the sand. It dislodges the impurities and washes them away. 
*   **Duration:** The entire backwashing process takes only about **15 minutes** and may need to be done daily or weekly depending on water quality.

---

### **Advantages of Rapid Sand Filters (Compared to Slow Sand Filters)**
| Feature | Rapid Sand Filter | Slow Sand Filter |
| :--- | :--- | :--- |
| **Space Requirement** | Occupies very little space | Occupies a large area |
| **Rate of Filtration** | 200 m.g.a.d. (40-50 times faster) | 2 - 3 m.g.a.d. |
| **Preliminary Storage** | Not required; deals with raw water directly | Plain sedimentation required |
| **Washing Method** | Easy **Backwashing** (takes ~15 mins) | Tedious scraping of the sand bed |
| **Operation Flexibility**| Highly flexible operation | Rigid, continuous operation needed |

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
---
