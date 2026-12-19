---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Bacterial Disease
up: 88
---

# Steps in Collection of Pus

### Preferred Specimens for Pus Collection
When collecting samples for the laboratory diagnosis of a bacterial infection, the quality of the specimen directly impacts the accuracy of the result. Aspirates and tissue biopsies are vastly superior to the use of swabs. However, depending on the clinical presentation, different methods can be employed.

### Methods of Pus Collection

#### 1. Needle Aspiration (Gold Standard)
Needle aspiration is the most preferred method for collecting a pus specimen, particularly for closed [[abscesses]] and deep wound infections. 
*   **Site Preparation:** The skin surface must be thoroughly decontaminated (e.g., using 70% isopropyl alcohol followed by an iodine solution) to avoid contamination with commensal flora.
*   **Aspiration:** Insert a sterile syringe into the depths of the lesion and aspirate the purulent exudate.
*   **Handling:** Expel any trapped air from the syringe to maintain an anaerobic environment.
*   **Sealing:** The needle should be safely removed and the syringe capped tightly, or the needle can be plunged into a sterile rubber cork to prevent oxygen exposure.

#### 2. Incision and Drainage
During a surgical intervention for larger abscesses, pus can be collected directly during incision and drainage.
*   The purulent material must be collected from the deeper, active aspects of the wound rather than the superficial necrotic tissue.

#### 3. Swab Collection (Least Preferred)
Using a sterile swab is generally considered inferior and should only be utilized when aspiration or tissue biopsy is not possible.
*   **Technique:** Roll the swab firmly over the active margin or deep within the wound surface to maximize microbial yield.
*   **Limitation:** Swabs are highly prone to drying out and easily become contaminated by indigenous skin flora. 

---

### Collection for Anaerobic Culture
Proper collection is critical if an anaerobic infection is suspected, as anaerobic bacteria rapidly die upon exposure to ambient oxygen.
*   **Syringe Method:** Aspirate the pus into an airtight syringe, plunge the needle into a sterile rubber cork, and transport it immediately.
*   **Vial/Bottle Method:** Pus and other exudates can be collected in small bottles featuring air-tight caps. These bottles must be filled completely to the top without leaving any airspace.
*   **Anaerobic Media:** Specimens should ideally be inoculated directly into an anaerobic culture medium such as Robertson's cooked meat broth and transported without delay.
*   **Swab Restrictions:** Routine swabs are highly unsatisfactory for anaerobic culture. If a swab must be used, it should be immediately placed into a dedicated transport medium (like Stuart's transport medium) to preserve viability.

---

### Transport and Storage Guidelines
*   **Immediate Transport:** Pus specimens should be transported to the microbiology laboratory immediately to prevent the death of fastidious organisms and the overgrowth of contaminants.
*   **Containers:** Use tightly sealed, leak-proof sterile containers. 
*   **Avoid Refrigeration Delays:** Extended delays in processing can compromise the recovery of pathogens; utilize proper transport media if a delay is unavoidable.

> [!warning] Diagram Alert
> flowchart depicting the step-by-step process of pus collection via needle aspiration versus swab method, including specific transport protocols for aerobic and anaerobic cultures

---

### Comparison of Pus Collection Methods

| Feature | Needle Aspiration | Swab Collection |
| :--- | :--- | :--- |
| **Overall Utility** | Highly recommended (Gold Standard) | Inferior, use only if necessary |
| **Risk of Contamination** | Low (bypasses surface flora) | High (picks up superficial flora) |
| **Anaerobic Suitability** | Excellent (if sealed with a rubber cork) | Unsatisfactory |
| **Specimen Volume** | Large, adequate for multiple tests | Minimal, prone to desiccation |

---

### Mnemonic for Pus Collection
To remember the best practices for collecting a pus specimen, use the mnemonic **ASPIRATE**:
*   **A** - **A**septic technique is mandatory to avoid skin flora.
*   **S** - **S**yringe is superior to a swab.
*   **P** - **P**urge air to protect anaerobic bacteria.
*   **I** - **I**mmediate transport to the laboratory.
*   **R** - **R**obertson's cooked meat broth for anaerobes.
*   **A** - **A**ir-tight containers must be used.
*   **T** - **T**issue biopsies or deep aspirates are ideal.
*   **E** - **E**xudates should be collected from the active margin of the wound.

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
