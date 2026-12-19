---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 405
---

# What is hotel sanitation

### **Sanitation of Eating Places (Hotel/Restaurant Sanitation)**

Hotel and restaurant sanitation refers to the stringent guidelines laid down for commercial eating establishments to prevent foodborne illnesses and ensure food safety. In India, the minimum standards for restaurants and eating houses are dictated by the **Model Public Health Act (1955)**. 

#### **Minimum Standards for Hotel Sanitation**

**1. Location and Structure**
*   **Location:** Must be far away from open drains, manure pits, stables, or any accumulation of filth and nuisances. 
*   **Floors:** Should be built higher than the adjoining land. Must be made of *impervious* material and easy to wash and keep clean. 

**2. Dining Rooms**
*   **Space:** Must not be less than **100 sq. feet** and should accommodate a maximum of **10 persons**. 
*   **Walls:** Smooth and impervious up to a height of **3 feet**. Corners must be rounded to prevent dirt accumulation. 
*   **Lighting & Ventilation:** Ample natural lighting aided by artificial lighting, with good air circulation. 

**3. Kitchen**
*   **Space:** Minimum floor space of **60 sq. feet**. 
*   **Flooring:** Impervious, smooth, easy to keep clean, and *non-slippery*. 
*   **Windows & Doors:** Window openings must be **25% of the floor area**. Doors and windows must be rat-proof, fly-proof, and of the self-closing type. 
*   **Ventilators:** Must cover at least **2% of the floor area** in addition to smoke pipes/exhausts. 

**4. Storage Facilities**
*   **Cooked Food:** Must have a separate room. Temperature control is mandatory for long-term storage. 
*   **Uncooked Food:** Perishable and non-perishable articles must be kept separately in rat-proof and vermin-proof spaces. Perishables strictly require cold storage. 

**5. Furniture & Fixtures**
*   Must be reasonably strong, dry, and easy to clean. 

**6. Waste & Refuse Disposal**
*   **Bins:** Refuse must be collected in covered, impervious bins. 
*   **Disposal:** Must be disposed off effectively at least **twice a day**. 

**7. Water Supply & Washing**
*   **Water Supply:** Must be from an independent, safe, adequate, and continuous source. 
*   **Washing Facilities:** Must be clearly designated. Cleaning of utensils and crockery must be done in **hot water** followed by proper disinfection. 

---

#### **Hygiene of Food Handlers**

Food sanitation rests heavily on the personnel handling the food. The infections commonly transmitted by food handlers include *typhoid, dysenteries, diarrheas, viral hepatitis, and staphylococcal/streptococcal infections*. 

*   **Medical Examination:** A complete pre-placement medical examination is mandatory. Anyone with a history of typhoid, diphtheria, chronic dysentery, tuberculosis, otitis media, or active skin infections/wounds must *not* be employed. 
*   **Daily Health Appraisal:** Day-to-day checking of staff; ill workers must be immediately excluded from food handling. 
*   **Personal Hygiene:** 
    *   **Hands:** Washed thoroughly with soap and water after visiting the lavatory. Finger nails kept trimmed and dirt-free. Handling of ready-to-eat food with bare hands should be minimized.
    *   **Hair:** Head coverings must be provided to prevent loose hair from falling into food. 
    *   **Clothing:** Clean *white overalls* should be worn. 
    *   **Habits:** Strict prohibition on smoking, coughing, sneezing, or licking fingers in the food preparation vicinity. 

---

### **Summary of Hotel Sanitation Standards**

| **Parameter** | **Key Standard Required** |
| :--- | :--- |
| **Kitchen Area** | Minimum 60 sq. feet; Non-slippery, impervious floor |
| **Dining Room** | Minimum 100 sq. feet (for 10 persons) |
| **Window Area** | 25% of floor area (Kitchen) |
| **Ventilation** | 2% of floor area |
| **Wall Smoothness** | Up to 3 feet height |
| **Refuse Disposal** | Covered bins, disposed twice daily |
| **Utensil Washing** | Cleaned in hot water + disinfected |

---

### **Mnemonic to Remember Hotel Sanitation Standards**

To remember the 10 key components of Hotel Sanitation: 
**"<u>L</u>oud <u>F</u>at <u>R</u>ats <u>K</u>eep <u>S</u>tealing <u>F</u>ood, <u>R</u>uining <u>W</u>ater, <u>W</u>ashing & <u>H</u>ygiene!"**

*   **L** - **L**ocation
*   **F** - **F**loors
*   **R** - **R**ooms (Dining)
*   **K** - **K**itchen
*   **S** - **S**torage (Cooked & Uncooked)
*   **F** - **F**urniture
*   **R** - **R**efuse disposal
*   **W** - **W**ater supply
*   **W** - **W**ashing facilities
*   **H** - **H**andlers (Food handlers)

---

### **Clinical Relevance**
Improper hotel sanitation directly contributes to explosive, common-source point epidemics of food poisoning (e.g., *Staphylococcus aureus* from handlers with boils/sneezing, or *Salmonella* from cross-contamination of raw meat). It is also the primary driver for enteric fevers (Typhoid) and Hepatitis A/E transmission in urban settings. Enforcing these standards breaks the **Sanitation Barrier (Faeces -> Fingers/Flies/Fomites/Food)** at the source.

> [!warning] Diagram Alert
> Flowchart demonstrating the Sanitation Barrier breaking the transmission cycle from Food Handlers/Environment to the Consumer via Food and Water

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
