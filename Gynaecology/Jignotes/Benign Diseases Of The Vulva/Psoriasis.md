---
status: pending
tags: []
subject: Gynaecology
topic: Benign Diseases Of The Vulva
up: 200
---
# Psoriasis

### Psoriasis of the Vulva

Psoriasis is a chronic, immune-mediated skin condition that can manifest on the [[vulva]]. While typically presenting as a dermatological issue involving extensor surfaces (elbows, knees, scalp), it is a significant cause of vulvar disease classified under **Red Patches and Plaques**.

#### Clinical Features
Unlike plaque psoriasis on other parts of the body, vulvar psoriasis presents differently due to the local environment (moisture and friction).

*   **Morphology:**
    *   Well-demarcated, erythematous (red) plaques or patches.
    *   **Absence of Scale:** The classic "silvery scales" typical of psoriasis are often **absent** on the vulva due to maceration from moisture and heat in the genital area.
    *   The surface usually appears moist and glazed.
*   **Symptoms:**
    *   Pruritus (itching) is common but can be variable.
    *   Soreness or burning sensation.
*   **Associated Signs:**
    *   **[[Psoriasis|Auspitz sign]]:** Pinpoint bleeding occurring after the removal of a scale (more useful in non-vulvar lesions).
    *   **Extragenital Lesions:** Look for lesions on the scalp, elbows, knees, or gluteal cleft to aid diagnosis.
    *   **Nail Changes:** Pitting or onycholysis (separation of the nail from the nail bed) may be present.

> [!warning] Diagram Alert
> diagram showing the difference between classic plaque psoriasis with silver scales on the elbow versus the moist, red, non-scaly appearance of psoriasis on the vulva

#### Diagnosis
*   **Clinical Examination:** Based on the characteristic appearance and presence of lesions elsewhere.
*   **Biopsy:** Required if the diagnosis is uncertain or if the lesion is atypical.
    *   Histology typically shows **acanthosis** (thickening of the skin) with elongation of rete ridges and parakeratosis.

---

### Psoriasis in Pregnancy (Generalized Pustular Psoriasis)
Formerly known as **Impetigo Herpetiformis**, this is a rare but severe variant of pustular psoriasis triggered by pregnancy.

*   **Presentation:**
    *   Erythematous plaques ringed by **sterile pustules** that enlarge and crust.
    *   Initially involves **intertriginous areas** (skin folds) but spreads to the torso, extremities, and oral mucosa.
    *   **Constitutional Symptoms:** Fever, malaise, nausea, and vomiting are common.
*   **Complications:**
    *   **Maternal:** [[Hospital Infection Control|Sepsis]] (secondary infection), massive fluid loss, hypovolemia.
    *   **Fetal:** Placental insufficiency, increased risk of stillbirth or fetal abnormalities due to maternal systemic illness.
*   **Course:**
    *   Typically resolves quickly in the puerperium.
    *   **Recurrence:** High risk of recurrence in subsequent pregnancies or with the use of [[oral contraceptives]].

#### Table: Management of Vulvar Psoriasis

| Condition Type | Treatment Modality | Specific Agents |
| :--- | :--- | :--- |
| **General Vulvar Psoriasis** | **Topical Steroids** | **Clobetasol ointment** (High potency); usually tapered after response. |
| | **Vitamin D Analogues** | **[[1,25-Dihydroxycholecalciferol\|Calcitriol]]**, **Tacalcitol**. |
| | **Keratolytics** | **Coal tar** preparations (less common now due to messiness). |
| **Pustular Psoriasis of Pregnancy** | **Systemic Therapy** | Systemic **[[Topical and Systemic Corticosteroids\|corticosteroids]]** (First line). |
| | **Immunosuppressants** | **[[Cyclosporine]]** (for refractory cases). |
| | **Supportive Care** | Antibiotics (for secondary infection), fluid and electrolyte replacement. |

> **Note on Topical Steroids:** Long-term use on the vulva can lead to skin atrophy; patients should be monitored closely.

#### Mnemonic for Psoriasis Features: **"SCALE"**
*   **S** - **S**ilver scales (often absent in vulva)
*   **C** - **C**lobetasol (treatment)
*   **A** - **A**uspitz sign (bleeding when scraped)
*   **L** - **L**ocation (extensor surfaces + genitals)
*   **E** - **E**rythematous plaques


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
