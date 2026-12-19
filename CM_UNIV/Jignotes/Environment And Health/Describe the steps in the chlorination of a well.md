---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 463
---

# Describe the steps in the chlorination of a well

### **Steps in the Chlorination of a Well**

The disinfection of a well is most effectively and economically achieved using bleaching powder. The standard procedure involves six sequential steps:

> [!warning] Diagram Alert
> Flowchart depicting the 6 sequential steps of well chlorination: Volume Calculation $\rightarrow$ Amount Estimation $\rightarrow$ Dissolution $\rightarrow$ Delivery $\rightarrow$ Contact Period $\rightarrow$ Testing

**1. Find the Volume of Water in the Well**
The first step is to accurately determine the volume of water present in the well.
*   Measure the depth of the water column (**h**) in metres.
*   Measure the diameter of the well (**d**) in metres to find the radius (**r**).
*   **Formula:** $Volume (litres) = 3.14 \times r^2 \times h \times 1000$. *(Note: One cubic metre = 1,000 litres of water)*

**2. Find the Amount of Bleaching Powder Required**
*   Estimate the exact chlorine demand of the well water using **Horrock’s Apparatus**.
*   *General Rule of Thumb:* Roughly **2.5 grams** of good quality bleaching powder is required to disinfect **1,000 litres** of water. This provides an approximate dose of 0.7 mg of applied chlorine per litre.

**3. Dissolve the Bleaching Powder in Water**
*   Place the calculated amount of bleaching powder in a bucket and make it into a thin paste. *Precaution: Do not place more than 100 grams of powder in a single bucket.*
*   Add water until the bucket is nearly three-fourths full, stir thoroughly, and allow it to sediment for 5 to 10 minutes. 
*   Transfer the clear supernatant (chlorine solution) to another bucket. 
*   <u>*Important:*</u> The chalk/lime sediment at the bottom must be discarded and **never poured into the well**, as it will increase the hardness of the water.

**4. Delivery of Chlorine Solution into the Well**
*   Lower the bucket containing the supernatant chlorine solution some distance below the well's water surface.
*   Agitate the water violently by moving the bucket both vertically and laterally. This ensures intimate mixing of the chlorine solution throughout the well water.

**5. Allow a Contact Period**
*   A minimum contact period of **1 hour** must be allowed before anyone is permitted to draw water for use.

**6. Perform the Orthotolidine Arsenite (OTA) Test**
*   After the 1-hour contact period, test the water for residual chlorine. 
*   If the "free" residual chlorine level is **< 0.5 mg/litre**, the entire chlorination procedure must be repeated before any water is drawn.

---

### **Mnemonic to Remember the Steps**
**<u>V</u>**ery **<u>A</u>**wesome **<u>D</u>**octors **<u>D</u>**rink **<u>C</u>**lean **<u>T</u>**ea!

*   **<u>V</u>ery:** **V**olume calculation
*   **<u>A</u>wesome:** **A**mount of bleaching powder
*   **<u>D</u>octors:** **D**issolve in a bucket
*   **<u>D</u>rink:** **D**eliver into the well
*   **<u>C</u>lean:** **C**ontact period (1 hour)
*   **<u>T</u>ea:** **T**est using OTA

---

### **Public Health & Clinical Relevance**
*   **Timing of Chlorination:** Wells are best disinfected at night after the day’s draw-off is complete. 
*   **Epidemic Management:** While routine chlorination can be done periodically, during epidemics of cholera and acute gastroenteritis, wells must be disinfected **every day**.
*   **Agent of Choice:** Bleaching powder is the most effective and cheapest agent. Potassium permanganate is *not* a satisfactory disinfecting agent and should not be used for this purpose.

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
