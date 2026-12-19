---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Bacterial Disease
up: 89
---

# Steps in Collection of Blood

### **Steps in Collection of Blood for Bacterial Culture**

**1. Timing of Collection**
*   Blood should be collected *prior* to the administration of antibiotics.
*   The ideal time for collection is during the febrile period (especially during chills or rigors) when the bacterial load in the bloodstream is highest.
*   Multiple blood cultures (typically 2-3 sets) collected over 24 hours yield better diagnostic results than a single sample.

**2. Site Selection**
*   The most common and preferred site is the antecubital vein.
*   **Crucial Clinical Rule:** If the patient has an existing intravenous (IV) line, blood must be drawn from a point *below* the IV line. Drawing blood above the line leads to dilution of the sample with the infused fluid, yielding false or inaccurate results.

**3. Skin Preparation (Asepsis)**
Strict aseptic conditions must be maintained to prevent contamination with indigenous skin flora (e.g., coagulase-negative Staphylococci or diphtheroids).
*   **Step 1:** Vigorously cleanse the skin site with 70% isopropyl alcohol.
*   **Step 2:** Apply an antiseptic solution such as tincture iodine or chlorhexidine and allow it to dry completely before venipuncture.

> **Mnemonic for Skin Prep:** **A-I-C** 
> **A**lcohol first, followed by **I**odine or **C**hlorhexidine.

**4. Volume of Blood**
*   **Adults:** Typically, 10–20 mL of fresh blood is drawn per venipuncture.
*   **Infants/Children:** Proportionately smaller volumes (e.g., 1–5 mL) are collected depending on the age and weight of the child.

**5. Inoculation into Blood Culture Bottles**
*   Blood is injected directly into blood culture bottles immediately at the bedside.
*   **Cap Protocol:** The rubber septum (cap) of the bottle must be thoroughly wiped with spirit or alcohol before piercing. 
*   The needle should be inserted directly through the rubber cap; the bottle should *never* be opened to avoid contamination from the external environment.

**6. Culture Media and Dilution**
*   **Dilution Ratio:** Blood must be diluted in the culture broth at a ratio of 1:5 to 1:10 (e.g., 5-10 mL of blood in 50 mL of brain heart infusion (BHI) broth).
*   **Purpose of Dilution:** Dilution is essential to overcome the inhibitory effects of natural bactericidal substances present in the blood (like [[Complement System|complement]] and [[Antibody]]) or any previously administered antibiotics.
*   **Anticoagulant:** Sodium polyanethol sulfonate (SPS), also known as liquoid, is added to the culture medium. It acts as an anticoagulant and neutralizes the bactericidal action of blood.

> [!warning] Diagram Alert
> Flowchart illustrating the step-by-step process of aseptic blood collection, dilution ratio (1:5 or 1:10), and bedside inoculation into culture bottles

### **Types of Blood Culture Media Systems**

| Type of Medium | Description | Advantage/Disadvantage |
| :--- | :--- | :--- |
| **Monophasic medium** | Contains 50–100 mL of liquid broth (e.g., BHI broth). | Requires repeated opening for blind subculturing, increasing the risk of contamination. |
| **Biphasic medium** (Castaneda's biphasic medium) | Contains both a solid BHI agar slope and liquid BHI broth in the same bottle. | **Advantage:** Subcultures are made simply by tilting the bottle so broth runs over the agar. Prevents contamination by avoiding cap removal. |
| **Automated systems** | Examples include BACTEC system or BacT/Alert. | Continuous automated monitoring of bacterial growth (detects CO2 production or pH changes); highly sensitive and rapid. |

**7. Transport and Incubation**
*   Inoculated bottles must be transported to the microbiology laboratory immediately.
*   If a delay is anticipated, bottles must be kept at room temperature or incubated at 37°C. 
*   They should *never be refrigerated* because cold temperatures can kill sensitive and fastidious pathogens like [[Haemophilus influenzae]] or [[Neisseria meningitidis]].
*   Standard incubation is done aerobically at 37°C.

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
