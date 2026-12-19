---
status: pending
tags: []
subject: Pharmacology
topic: Coagulation
up: 677
---

# Ethamsylate

*Disclaimer: The information presented below is from outside of the given text material, and you may want to independently verify it.*

### **Ethamsylate**

**Overview**
Ethamsylate is a systemic haemostatic agent (styptic) widely used to manage and prevent capillary bleeding and microvascular hemorrhage. Unlike specific procoagulants, it acts strictly at the microvascular level. 

**Mechanism of Action**
*   **Improves Platelet Adhesion**: Enhances the interaction of [[platelets]] with the damaged capillary endothelium.
*   **Restores Capillary Resistance**: Reduces capillary fragility and permeability, thereby limiting blood loss.
*   **Inhibits Prostaglandin Synthesis**: Blocks the production of vasodilatory [[prostaglandins]] (such as [[prostacyclin]]), mitigating increased vascular permeability.
*   *Important Note:* It does *not* activate the coagulation cascade or promote fibrin formation. Therefore, it does not alter normal [[Abnormalities of Coagulation|prothrombin time]] (PT) or activated partial thromboplastin time (aPTT).

> [!warning] Diagram Alert
> Flowchart showing Ethamsylate action on damaged capillary endothelium leading to increased platelet adhesion and decreased capillary permeability, visually separated from the coagulation cascade

**Pharmacokinetics**
*   **Absorption**: Readily absorbed after oral and intramuscular administration.
*   **Distribution**: Widely distributed in tissues; crosses the placental barrier and is excreted in [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]].
*   **Metabolism & Excretion**: Undergoes minimal hepatic metabolism; predominantly excreted unchanged via the kidneys into the urine.

**Clinical Indications**
*   **Gynecology**: Management of menorrhagia (heavy menstrual bleeding) and dysfunctional uterine bleeding.
*   **Surgery**: Prevention and treatment of post-operative bleeding, especially in highly vascular and delicate surgeries (e.g., [[tonsillectomy]], tooth extraction, [[prostatectomy]]).
*   **Neonatology**: Prophylaxis of periventricular hemorrhage in premature or low-birth-weight neonates.
*   **General Medicine**: Management of [[Vitamin K|epistaxis]] (nosebleeds), [[hematuria]], and melena.

**Adverse Effects**
Ethamsylate is generally well-tolerated, but can occasionally present with:
*   **Gastrointestinal System**: Nausea, vomiting, diarrhea, abdominal discomfort.
*   **[[Central Nervous System]]**: Headache, dizziness.
*   **Dermatological System**: Skin rashes, allergic reactions.
*   **[[Omega-3 Fatty Acid#Cardiovascular System|Cardiovascular System]]**: Transient hypotension (typically only following rapid intravenous administration).

**Contraindications and Precautions**
*   Known hypersensitivity to Ethamsylate.
*   Acute porphyria.
*   Use with caution during pregnancy and [[Physiology of Lactation|lactation]].

**Mnemonic**
To remember the key features of Ethamsylate, use the mnemonic **ETHAM**:
*   **E** - Endothelial resistance is increased.
*   **T** - Thrombocytes (platelets) adhesion is promoted.
*   **H** - Hemorrhage from capillaries is controlled.
*   **A** - Avoid in acute porphyria.
*   **M** - Menorrhagia is a prime indication.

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
---
