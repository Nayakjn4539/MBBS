---
status: pending
tags: []
subject: Pharmacology
topic: General Pharmacology Principles
up: 1
---

# Over The Counter Drugs

### Definition of Over-The-Counter (OTC) Drugs
Over-the-counter drugs (often referred to as non-prescription drugs or home remedies) are medications that can be legally procured by consumers without a valid medical prescription from a registered medical practitioner. 

### Key Characteristics
*   **Safety Profile:** They possess a wide margin of safety and are considered relatively harmless for use by the general public without direct medical supervision.
*   **Regulatory Control:** They represent the least strictly controlled category of medicines. They fall completely outside restricted regulatory schedules (e.g., they are *not* included in Schedule H, Schedule G, or Schedule X under Indian drug regulations).
*   **Availability:** Due to their established safety profile, they can often be sold in general retail outlets and grocery stores, rather than exclusively in licensed pharmacies.
*   **Indications:** They are primarily used for the symptomatic relief of minor, self-limiting, and easily recognizable ailments (e.g., mild pain, fever, acidity, and occasional constipation).

> [!warning] Diagram Alert
> Flowchart showing the classification of pharmaceutical drugs into strictly controlled Prescription Drugs (Schedule H, X, G) and loosely controlled Non-Prescription/OTC Drugs

### Common Examples of OTC Drugs
The following are the most frequently utilized classes of OTC medications:
1.  **Simple analgesics and Antipyretics:** [[Paracetamol]] ([[acetaminophen]]), [[Aspirin#Aspirin|Aspirin]] (typically in lower doses).
2.  **Gastrointestinal agents:** Antacid preparations for dyspepsia, and [[Laxatives]] (such as [[senna]] and [[lactulose]]) for constipation.
3.  **Topical agents:** Analgesic balms and mild antiseptics.
4.  **Nutritional supplements:** [[Vitamins]], Ferrous salts (iron supplements), and minerals.

**Mnemonic to remember common OTC drug classes:** 
Think of the word **PAVAL** to remember what you can grab quickly from a store:
*   **P** - Paracetamol (and other simple pain relievers)
*   **A** - Antacids
*   **V** - Vitamins
*   **A** - Analgesic balms
*   **L** - Laxatives

### Differences Between OTC and Prescription Drugs

| Feature | Over-the-counter drugs | Prescription drugs |
| :--- | :--- | :--- |
| **Procurement** | Can be purchased directly by the consumer | Requires a valid prescription from a medical practitioner |
| **Toxicity and Risk** | Low potential for abuse, addiction, or severe [[Tricyclic Antidepressants - Predominantly NA reuptake Inhibitors#Adverse Drug Reactions\|adverse drug reactions]] | Higher potential for [[Folate#Toxicity\|toxicity]], abuse, or dependency |
| **Regulatory Status**| Excluded from strict prescription schedules | Strictly controlled under specific laws (e.g., Schedule H, Schedule X) |
| **Point of Sale** | General stores, supermarkets, and pharmacies | Licensed pharmacies only, dispensed by a pharmacist |
| **Common Examples** | Paracetamol, Antacids, Senna | Antibiotics, Antipsychotics, [[Opioid analgesics]] |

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
