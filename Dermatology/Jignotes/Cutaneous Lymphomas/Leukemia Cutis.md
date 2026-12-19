---
status: pending
tags: []
subject: Dermatology
topic: Cutaneous Lymphomas
up: 297
---

# Leukemia Cutis

Leukemia cutis refers to the infiltration of the skin by neoplastic leukocytes (leukemia cells), resulting in clinically identifiable cutaneous lesions. It can occur in any type of leukemia but exhibits specific morphological patterns and clinical timelines.

#### Clinical Timing and Presentation
The appearance of leukemic infiltrations in the skin usually occurs concomitantly with or subsequent to the diagnosis of systemic leukemia. 

*   **Relapse Indicator:** The skin may serve as a primary site of relapse following chemotherapy, particularly in patients who initially presented with leukemia cutis.
*   **Aleukemic leukemia cutis:** A rare phenomenon where cutaneous leukemic infiltrations are identified while the bone marrow and [[Acute Myeloid Leukemia#Peripheral Blood|peripheral blood]] remain completely normal.

#### Morphological Features
The clinical presentation of leukemia cutis is highly variable, but typical lesions share characteristic colors and textures.

**Classic Presentations**
*   **Most Common:** Multiple papules or nodules (accounting for 60% of cases) or **infiltrated plaques** (26% of cases).
*   **Color:** Typically flesh-colored, erythematous, or **violaceous (plum-colored)**.
*   **Palpation:** Characteristic **rubbery** consistency.
*   **Surface:** Ulceration is exceptionally uncommon in primary leukemia cutis.
*   **Facial Involvement:** Extensive infiltration of the face can result in a thickened, furrowed appearance known as leonine facies.

> [!warning] Diagram Alert
> illustrations comparing the clinical appearance of plum-colored rubbery nodules of leukemia cutis versus reactive neutrophilic dermatoses

**Less Common and Rare Manifestations**
*   Subcutaneous nodules resembling [[erythema nodosum]] or panniculitis.
*   [[Hemorrhagic Disorders|Ecchymoses]] and palpable purpura.
*   [[Erythroderma]] (widespread skin redness).
*   Ulcerations mimicking [[Adnexal Tumours|pyoderma gangrenosum]] or venous stasis ulceration.
*   Urticaria-like or guttate psoriasis-like lesions.
*   Rarely, lesions can mimic a [[Gastric Adenocarcinoma|Sister Mary Joseph nodule]] or appear as cutaneous sarcoidal lesions.

#### Associations with Specific Leukemia Subtypes
Certain morphological presentations are highly suggestive of specific underlying leukemic variants. 

| Clinical Presentation | Associated Leukemia Subtype |
| :--- | :--- |
| **Gingival hypertrophy** (gingival infiltration) | Acute myelomonocytic leukemia |
| **Arciform lesions** | Juvenile [[Chronic Myeloid Leukemia\|chronic myelogenous leukemia]] (CML) |
| **Urticaria pigmentosa**-like lesions | [[Acute lymphoblastic leukemia]] (ALL) |
| **[[Stasis dermatitis]]**-like or chilblains-like lesions | Myelogenous leukemia |
| Pruritic **exfoliative erythroderma** & eosinophilic insect-bite like reactions | [[Chronic lymphocytic leukemia]] (CLL) |

#### Differential Diagnosis of Skin Lesions in Leukemia Patients
When evaluating a patient with leukemia who develops skin lesions, the differential diagnosis is broad. Not all lesions are direct leukemic infiltrates. 

**Mnemonic:** Think of **D-I-R-L** (Diagnosis In Real Life) to remember the 4 main categories of skin lesions in leukemia patients.
1.  **D**rug reactions
2.  **I**nfections
3.  **R**eactive conditions
4.  **L**eukemia cutis

| Category | Typical Clinical Features & Examples |
| :--- | :--- |
| **1. Drug Reactions** | Manifests as [[erythema multiforme]], morbilliform eruptions, or acral erythema. |
| **2. Infections** | Often presents as purpuric papules, pustules, or plaques. **Ulceration is typical** (differentiating it from rubbery, non-ulcerating leukemia cutis). Includes bacterial, fungal, or viral etiologies (e.g., [[HSV Infection\|herpes simplex]], herpes zoster presenting with erosive/vesicular lesions). |
| **3. Reactive Conditions** | Characterized by a spectrum of **neutrophilic dermatoses** (e.g., [[Sweet syndrome]], pyoderma gangrenosum, neutrophilic hidradenitis, [[leukocytoclastic vasculitis]]). Can also present as transient acantholytic dermatosis, granulomatous rosacea-like leukemid, or cutaneous reactive angiomatosis. |
| **4. Leukemia Cutis** | Direct tumor cell infiltration. Plum-colored, rubbery nodules/plaques, often without ulceration. |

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
