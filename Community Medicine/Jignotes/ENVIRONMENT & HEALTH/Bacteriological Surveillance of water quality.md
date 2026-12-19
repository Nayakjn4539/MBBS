---
status: pending
tags: []
subject: Community Medicine
topic: ENVIRONMENT & HEALTH
up: 313
---

### **Bacteriological Surveillance of Water Quality**

**Bacteriological surveillance** is a critical component of public health to ensure the safety of drinking water. Since it is difficult, time-consuming, and expensive to test for every specific pathogen (e.g., *Salmonella typhi*, *Vibrio cholerae*), surveillance relies on the detection of **indicator organisms**.

### **1. Bacteriological Indicators of Water Quality**

These organisms indicate faecal pollution. If they are present, it is assumed that pathogens may also be present.

| **Indicator Organism** | **Significance** | **Key Features** |
| :--- | :--- | :--- |
| **1. Coliform organisms** (e.g., *E. coli*) | **Primary Indicator** | • Constantly present in human intestine (billions excreted daily).<br>• Easily detected (1 in 100ml).<br>• Survives longer than pathogens.<br>• greater resistance to natural purification forces. |
| **2. Faecal Streptococci** | **Recent** Pollution | • Regularly found in faeces but in smaller numbers.<br>• *Confirmatory evidence* of recent pollution. |
| **3. [[Clostridium perfringens]]** | **Remote** (Old) Pollution | • Spores survive for a long time in water.<br>• Resists chlorination.<br>• Presence suggests contamination occurred at a remote time or a lapse in filtration. |

---



---

### **3. Methods of Bacteriological Examination**



#### **D. Colony Count**
*   Colonies counted on nutrient agar plates incubated at 37°C and 22°C.
*   **Significance:** Provides an estimate of general bacterial purity. A sudden increase in colony count indicates contamination.

> [!warning] Diagram Alert
> Flowchart showing the steps of Multiple Tube Method: Presumptive Test -> Confirmatory Test -> Completed Test

---

### **4. WHO Guidelines for Drinking Water Quality**

The following bacteriological standards are recommended:

| **Water Source**                               | **Guideline Value (Standard)**                                                                   |
| :--------------------------------------------- | :----------------------------------------------------------------------------------------------- |
| **All water intended for drinking**            | **[[E. coli]] or thermotolerant coliform bacteria must NOT be detectable in any 100 ml sample.** |
| **Treated water entering distribution system** | **E. coli or thermotolerant coliform bacteria must NOT be detectable in any 100 ml sample.**     |
| **Treated water in distribution system**       |                                                                                                  |

---

### **5. Interpretation of Results**



---

### **Mnemonic for Indicators**

**"S-R, C-O"** (Like a Senior Resident and Co-worker)
*   **S**treptococci = **R**ecent pollution.
*   **C**lostridium = **O**ld (Remote) pollution.

### **Clinical Relevance**
Failure in bacteriological surveillance can lead to outbreaks of:
*   **Viral:** [[Hepatitis A]], [[Hepatitis E]], Poliomyelitis.
*   **Bacterial:** [[Cholera]], [[Typhoid fever]], Bacillary Dysentery.
*   **Protozoal:** Amoebiasis, Giardiasis.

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
