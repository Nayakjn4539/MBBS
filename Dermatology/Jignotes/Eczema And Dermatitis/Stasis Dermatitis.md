---
status: pending
tags: []
subject: Dermatology
topic: Eczema And Dermatitis
up: 23
---


# Stasis Dermatitis (Gravitational Eczema)

Stasis dermatitis, also referred to as gravitational eczema or venous eczema, is an endogenous eczematous reaction that serves as a cutaneous marker for [[chronic venous insufficiency]] and venous hypertension. Under the CEAP (Clinical-Etiology-Anatomy-Pathophysiology) classification for venous disorders, it represents the *C4a* clinical stage.

### Pathogenesis

The development of stasis dermatitis is intricately linked to impaired venous return, most often affecting individuals whose occupations require prolonged standing, such as teachers, laborers, and athletes. 

1. **Venous Pooling:** Prolonged standing and incompetent venous valves lead to venous hypertension and blood stasis in the dependent parts of the lower extremities. 
2. **Microvascular Changes:** The elevated hydrostatic pressure forces the diapedesis of red blood corpuscles (RBCs) into the surrounding interstitial tissue. 
3. **Pigment Deposition:** As the extravasated RBCs undergo hemolysis, hemosiderin and [[melanin]] are deposited in the dermis, yielding the characteristic yellowish or light-brown pigmentation.
4. **Inflammatory Cascade:** The presence of extravasated fluid and breakdown products triggers an inflammatory eczematous response in the overlying epidermis.

> [!warning] Diagram Alert
> Flowchart detailing the pathogenesis of stasis dermatitis from venous hypertension to diapedesis, hemosiderin deposition, and subsequent eczematous inflammatory changes

### Clinical Features

The morphological presentation of stasis dermatitis depends on the chronicity of the underlying venous hypertension. 

*   **Classic Site of Predilection:** The lower third of the leg, specifically localized just superior to the medial malleolus.
*   **Associated Vascular Signs:** Patients routinely display [[varicose veins]], tortuous vessels, and [[Minor Ailments During Pregnancy#Pedal Edema|pedal edema]].

| Disease Stage | Morphological Presentation |
| :--- | :--- |
| **Early / Acute Phase** | Begins with dependent [[edema]] and erythema. Presence of pinpoint petechiae around the ankles due to RBC extravasation. May be highly exudative (weepy). |
| **Subacute Phase** | Erythematous, scaling plaques. Stippled and confluent yellowish to light-brown hyperpigmentation begins to emerge. |
| **Chronic Phase** | Intensely pruritic, dry, and scaly skin. Progressive lichenification (thickening, hyperpigmentation, and increased skin markings). Skin may develop severe sclerosis ([[lipodermatosclerosis]]). |

### Complications

If left untreated, stasis dermatitis can progress to cause significant morbidity:
*   **[[Stasis Ulcers|Venous Ulceration]] (Stasis Ulcers):** Large, indolent ulcers often covered with a floor of red granulation tissue. 
*   **Secondary Infection:** The compromised skin barrier is highly susceptible to superadded bacterial infection.
*   **Eczematization & Autosensitization:** The localized eczema can spread, and patients have a high risk of developing [[allergic contact dermatitis]] to applied topical medicaments.
*   **Malignant Transformation:** Infrequently, chronic non-healing ulcers can undergo malignant change, resulting in a [[squamous cell carcinoma]] known as [[Pre-Malignant Skin Lesions|Marjolin's ulcer]].

### Diagnosis and Differential Diagnosis

Diagnosis is primarily clinical, based on the characteristic morphology localized to the medial malleolus in the presence of varicose veins.

It must be differentiated from:
*   **[[Cellulitis]]:** Presents with acute unilateral warmth, tenderness, and fever, unlike the chronic, bilateral, and pruritic nature of stasis dermatitis.
*   **[[Acute Eczematous Dermatitis|Contact Dermatitis]]:** Frequently co-exists due to sensitization from applied topical antibiotics or vehicles; patch testing may be required if the dermatitis worsens despite appropriate therapy.
*   **[[Pigmented Purpuric Dermatoses]] (e.g., Schamberg's disease):** Diffuse, pinpoint "cayenne-pepper" macules that do not form well-circumscribed eczematous plaques, although venous insufficiency may play a role in their localization.

### Management

The management approach is twofold: alleviating the inflammatory symptoms and correcting the underlying venous insufficiency.

*Mnemonic for Management: **ELEVATE***
*   **E** - **Elevation** of the foot end of the bed to reduce edema.
*   **L** - **Low-potency Corticosteroids** used cautiously to relieve irritation and pruritus; potent steroids must be strictly avoided to prevent skin thinning and breakdown.
*   **E** - **[[Emollients]]** to treat the dry, scaly component of the eczema.
*   **V** - **Venous surgery** for incompetent perforators or varicose veins.
*   **A** - **Antibiotics** (systemic) are indicated if a secondary bacterial infection is present.
*   **T** - **Tight compression** using support stockings or a compression bandage is strongly recommended daily.
*   **E** - **Engrafting (skin grafting)** is an option for treating large, recalcitrant venous ulcers.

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
