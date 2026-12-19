---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 481
---

# Write the uses of abate

### **Uses of Abate (Temephos) in Public Health**

**Abate** (generic name: *Temephos*) is a highly effective, synthetic organophosphorus insecticide primarily utilized as a **larvicide** in environmental health and vector control programs. Because it hydrolyzes quickly in water and possesses extremely low mammalian toxicity, it is uniquely safe for use in human drinking water sources. 

Here are the specific uses of Abate in Community Medicine:

#### **1. Control of Mosquito Larvae (Anti-Larval Measure)**
*   Abate is highly effective against the aquatic larval stages of ***Anopheles*** (Malaria), ***Aedes*** (Dengue, Yellow Fever), and ***Culex*** (Filariasis) mosquitoes.
*   **Application:** It is specifically useful for treating domestic water containers, overhead tanks, and wells to control *Anopheles stephensi*, the primary vector for urban malaria.
*   **Concentration:** It is applied at a safe concentration of **1.0 ppm** (parts per million) in drinking water. For general water surfaces, the dosage is 56-112 grams per hectare.

#### **2. Eradication of Cyclops (Water Fleas)**
*   Abate is used chemically to destroy **Cyclops**, the crustacean intermediate host responsible for transmitting Guinea worm disease (Dracunculiasis).
*   **Concentration:** It effectively kills cyclops at a concentration of **1 mg/litre**. 

#### **3. Control of Blackfly Larvae**
*   It is used to eliminate the larvae of *Simuliidae* (Blackflies), which are the vectors for Onchocerciasis (River Blindness).
*   **Application:** Abate is added directly to rapidly flowing river water in weekly doses of **0.05 to 0.1 mg/litre** over a 10-minute period. It kills the larvae without causing harmful effects to mammals or other aquatic fauna.

---

### **Summary Table: Target Vectors and Dosage**

| Target Vector | Disease Prevented | Required Concentration / Dosage |
| :--- | :--- | :--- |
| **Mosquito Larvae** | Malaria, Dengue, Filariasis | **1.0 ppm** (or 56–112 g/hectare),, |
| **Cyclops** | Guinea Worm Disease | **1 mg/litre**, |
| **Blackfly Larvae** | Onchocerciasis | **0.05 to 0.1 mg/litre** (weekly for 10 mins) |

---

### **Key Properties & Public Health Importance**
*   **Least Toxic:** It has the lowest toxicity among all organophosphorus compounds, making it safe for community water supplies.
*   **Biodegradable:** It replaces highly persistent compounds like DDT because it degrades readily and avoids severe environmental contamination.
*   **Strictly a Larvicide:** It is important to note that Abate is heavily focused on aquatic stages and is *less effective as an adulticide*.

💡 **Mnemonic to remember the targets of Abate:**
**"B. C. M. Abate"** 
Imagine a superhero utilizing Abate: <u>**B**</u>atman <u>**C**</u>atches <u>**M**</u>osquitoes with **Abate**!
*   **B** = **B**lackflies
*   **C** = **C**yclops
*   **M** = **M**osquitoes

🌟 **Clinical & Public Health Relevance:** 
The discovery and use of Abate were monumental in the global campaign to eradicate Dracunculiasis (Guinea worm disease). Because Guinea worm is exclusively a water-based disease, treating unsafe step-wells and ponds with Abate breaks the chain of transmission directly at the source. Furthermore, its safety profile allows health workers to confidently treat urban overhead tanks without risking acute chemical poisoning in the household.

> [!warning] Diagram Alert
> A flowchart showing the application of Abate in different water sources (domestic containers, step-wells, rivers) pointing to the destruction of specific larvae (Mosquitoes, Cyclops, Blackflies) and the resulting prevention of their respective diseases.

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
