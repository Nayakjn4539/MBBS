---
status: pending
tags: []
subject: Dermatology
topic: Hair Disorders
up: 211
---

# Hypertrichosis

**Definition and Key Characteristics**
Hypertrichosis is defined as the excessive growth of terminal hair or vellus hair in any part of the body that does *not* follow an androgen-induced or androgen-dependent pattern. 
*   **Key Exam Distinction**: It must be differentiated from [[Hirsutism]], which is strictly the excess growth of hair in a male-pattern (androgen-dependent) distribution in females.

> [!warning] Diagram Alert
> Table or flowchart comparing the clinical distribution of hypertrichosis (generalized or localized, non-androgen dependent) versus hirsutism (face, chest, abdomen, androgen-dependent)

---

### Classification and Etiology

Hypertrichosis can be broadly classified into **generalized** and **localized** forms, both of which can be further subdivided into **congenital** or **acquired** etiologies.

| Classification | Congenital Causes | Acquired Causes |
| :--- | :--- | :--- |
| **Generalized Hypertrichosis** | • Congenital hypertrichosis lanuginosa | • Medications (see below)<br>• Hepatic porphyrias<br>• Underlying neoplasm (Acquired hypertrichosis lanuginosa) |
| **Localized Hypertrichosis** | • Congenital nevocytic nevi<br>• Spinal dysraphism (midline sacral hair tuft)<br>• Anterior cervical hypertrichosis<br>• Simple nevoid hypertrichosis | • Postinflammatory hypertrichosis<br>• Underlying neoplasm |

---

### Specific Clinical Variants

#### Congenital Hypertrichosis Lanuginosa
*   **Genetics**: Fully penetrant, X-linked dominant trait.
*   **Clinical Presentation**: 
    *   The entire body is covered with fine vellus hairs measuring 2–10 cm in length.
    *   **Spared Areas**: The palms and soles are characteristically spared.
    *   **Scalp Hair**: Appears normal.
*   **Systemic Associations**: Highly associated with dental anomalies and gingival fibromatosis.

#### Sacral Midline Hypertrichosis (Faun Tail)
*   **Clinical Significance**: Localized hypertrichosis over the sacral midline is a critical cutaneous marker (red flag) for an underlying spinal dysraphism (e.g., spina bifida occulta).

---

### Drug-Induced Hypertrichosis

Systemic medications are a frequent cause of acquired generalized hypertrichosis. 

*Mnemonic to remember common drug causes:* **"ME P^2 C^2"** (My Extra Pilosity Prevents Clear Cutis)
*   **M** – Minoxidil
*   **E** – Efalizumab
*   **P** – [[Phenytoin]]
*   **P** – Psoralens
*   **C** – [[Cyclosporine]]
*   **C** – Corticosteroids

---

### Management and Treatment Modalities

Treatment is heavily focused on physical removal of the hair and addressing any underlying systemic cause or discontinuing offending medications. 

**Non-Medical / Physical Methods**
*   Bleaching
*   Trimming and shaving
*   Plucking and waxing
*   Chemical depilatories
*   Electrosurgical epilation

**Laser and Light Therapy**
Provides long-term hair reduction. Selection of the specific modality depends on the patient's Fitzpatrick skin type.
*   **Long-pulse Nd:YAG laser**: The safest and most effective option for patients with dark skin types.
*   **Diode laser**
*   **Ruby laser**
*   **Alexandrite laser** (short-pulse and long-pulse)
*   **Intense pulsed light sources**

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
