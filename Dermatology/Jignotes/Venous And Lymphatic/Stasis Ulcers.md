---
status: pending
tags: []
subject: Dermatology
topic: Venous And Lymphatic
up: 180
---

# Stasis Ulcers

### Stasis Ulcers (Venous Leg Ulcers)

**Stasis ulcers** are the most severe and debilitating complication of chronic venous insufficiency and venous hypertension. They are chronic, hard-to-heal wounds predominantly occurring on the lower extremities, typically heralded by preceding skin changes such as [[stasis dermatitis]].

#### Etiology and Pathogenesis
*   **Primary Cause:** Venous hypertension caused by venous valvular incompetence, [[varicose veins]], or congenital absence of valves.
*   **Secondary Causes:** Prior [[deep vein thrombosis]] (DVT) leading to incomplete recanalization, valvular destruction, and reflux through incompetent perforators.
*   **Mechanism:** Persistent high venous pressure leads to pooling of blood and leakage of red blood cells and plasma proteins into the interstitial space. The subsequent breakdown of red blood cells leaves behind hemosiderin deposits. The resulting local tissue hypoxia and chronic inflammation lead to [[tissue necrosis]] and frank ulceration.

#### Clinical Features
*   **Preceding Signs:** Starts as localized non-pitting edema followed by stasis dermatitis (erythema, eczematous scaling, weeping, or lichenification).
*   **Color Changes:** Characteristic yellowish or light-brown pigmentation due to hemosiderin and melanin deposition, often accompanied by sclerosis (hardening) of the skin.
*   **Classic Location:** The lower third of the lower legs, with a strong predilection for the region just superior to the **medial malleolus**.
*   **Ulcer Morphology:**
    *   Usually large, indolent, and relatively painless (unless infected or accompanied by severe edema).
    *   The base/floor is typically covered with red **granulation tissue** and may contain yellow, adherent, fibrinous slough.
    *   Borders are generally irregular and sloping.

> [!warning] Diagram Alert
> Illustration showing the lower leg with a large, irregular ulceration situated near the medial malleolus, surrounded by hyperpigmented, brown, sclerotic skin and varicose veins.

#### Diagnosis and Evaluation
The diagnosis is predominantly clinical, but specific investigations are crucial to rule out concomitant arterial disease and formulate a safe management plan.

| Investigation | Purpose & Findings |
| :--- | :--- |
| **Venous rheography / Duplex ultrasound** | Non-invasive test to confirm venous insufficiency, map out varicose veins, and identify focal venous valvular incompetence. |
| **Ankle-brachial index (ABI)** | Essential to rule out coexistent arterial insufficiency. Crucial before applying compression therapy (compression is contraindicated in severe arterial disease). |
| **Skin biopsy** | Indicated for ulcers in atypical locations, those failing to respond to proper therapy, or those with normal rheography. Used to rule out [[vasculitis]], [[Human Papillomavirus - Epidermodysplasia Verruciformis#Malignant Transformation\|malignant transformation]], or rare causes like [[Adnexal Tumours\|pyoderma gangrenosum]]. |
| **Tissue homogenate culture** | Preferred over surface swabs to identify true invasive bacterial pathogens if clinical signs of deep infection are present. |

#### Complications
*   **Bacterial infection / [[Cellulitis]]:** Indicated by expanding erythema, sudden enlargement of the ulcer, or increasing pain.
*   **[[Allergic contact dermatitis]]:** Patients with stasis dermatitis are at a very high risk of developing contact allergy to topical medications (e.g., neomycin, bacitracin).
*   **Malignant transformation:** Chronic, non-healing ulcers may rarely develop into a [[squamous cell carcinoma]] (known as a [[Pre-Malignant Skin Lesions|Marjolin's ulcer]]).

#### Management and Treatment
Treatment requires a multipronged, patient-compliant approach centered on reducing edema and promoting venous return.

**1. Mechanical & General Measures**
*   **Compression therapy:** The absolute mainstay of treatment. Inelastic bandages (short-stretch) or multilayer compression systems (e.g., **Unna boots**, Profore boot) are significantly more effective than standard elastic bandages (e.g., ACE wraps) for reducing venous hypertension.
*   **Leg elevation:** The leg should be elevated above the level of the heart for at least 2 hours twice daily to facilitate venous drainage and decrease tissue hypoxia.
*   **Activity modification:** Avoid prolonged standing or cramped sitting. 

**2. Local Wound Care**
*   **Debridement:** Weekly gentle debridement of necrotic, fibrinous tissue stimulates the formation of a healthy granulation base.
*   **Dressings:** Use semipermeable dressings; initially, highly absorbent padding may be needed as the wound transitions into a healing, exudative phase.
*   **Topical agents:** 
    *   **Metronidazole gel (0.75%)**: Instilled directly into the wound to decrease exudate and eliminate the foul odor caused by anaerobic bacterial overgrowth.
    *   *Avoid routine topical antibiotics* due to the high risk of allergic contact dermatitis.
    *   Topical growth factors (e.g., platelet-derived growth factor) can be considered for refractory ulcers.

**3. Systemic Therapy**
*   **Pentoxifylline:** Administered at 400–800 mg three times daily in combination with compression; it improves microcirculation and accelerates the healing of refractory venous ulcers.
*   **Oral Antibiotics:** Reserved *strictly* for clinical signs of invasive infection (e.g., cellulitis), guided by deep tissue culture sensitivities.
*   **Diuretics:** Generally overused and *not* indicated for localized venous stasis, unless there is a central cause for fluid retention (e.g., [[heart failure]], cirrhosis).

**4. Surgical Interventions**
*   **Skin grafting:** Split-thickness skin grafts or bilayer artificial skin grafts may be used for large, recalcitrant ulcers.
*   **Corrective surgery:** Ligation or surgical correction of incompetent perforators and stripping of varicose veins to correct the underlying hemodynamic defect.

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
