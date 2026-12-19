---
status: pending
tags: []
subject: Dermatology
topic: Urticaria And Erythemas
up: 186
---

# Erythema Multiforme

Erythema multiforme (EM) is an acute, immune-mediated cytotoxic dermatitis. It was originally described in 1860 by von Hebra as erythema exudativum multiforme. Although it was previously grouped on a spectrum with [[Stevens-Johnson syndrome]] (SJS) and [[toxic epidermal necrolysis]] (TEN), it is now considered a distinct entity primarily triggered by infections, whereas SJS and TEN are typically drug-induced.

#### Classification
Erythema multiforme is classified into several clinical variants based on the inciting agent and the severity of systemic and mucosal involvement:
*   **Herpes simplex–associated EM (HAEM) / [[Erythema Multiforme|Erythema multiforme minor]]:** The classic, most common form, strongly associated with a preceding [[Herpes simplex virus]] infection. It primarily affects the skin with limited or no mucosal involvement.
*   **Erythema multiforme major:** A more severe form characterized by multiple mucous membrane involvement, intense lesions, fever, and arthralgias. It is most frequently caused by [[Mycoplasma Pneumoniae|Mycoplasma]] infection.
*   **Chronic oral EM:** Restricted primarily to the oral cavity.
*   **Contact dermatitis–induced EM:** Triggered by localized allergic contact reactions.
*   **Radiation-induced EM:** Triggered by cranial radiation therapy, especially when combined with prophylactic [[phenytoin]]. 
*   **Idiopathic:** Occurs without an identifiable trigger.

#### Etiology
The pathogenesis is rooted in a type IV (cell-mediated) hypersensitivity reaction involving cytotoxic T cells. 

*   **Infections (Most Common):**
    *   **Herpes simplex virus (HSV):** HSV-1 is the most common infectious trigger overall.
    *   **Mycoplasma pneumoniae:** The most common trigger for EM major.
    *   **Other infections:** Hepatitis A, [[histoplasmosis]], coccidioidomycosis, and Orf.
*   **Drugs (Less Common):** 
    *   Although medications are the primary cause of SJS/TEN, they can occasionally trigger EM. Implicated drugs include antimalarials, NSAIDs, and [[sulfonamides]].
*   **Other Conditions:** 
    *   [[Systemic lupus erythematosus]] (SLE), [[ulcerative colitis]], and [[Crohn's disease]].

> **Mnemonic:** To remember the most high-yield causes of Erythema Multiforme, think **H M D**: 
> **H**erpes simplex (EM minor)
> **M**ycoplasma pneumoniae (EM major)
> **D**rugs (less common)

#### Clinical Features
EM is a recurrent, self-limited disease that typically affects young adults, with peak occurrences in the spring and fall. Each episode generally lasts 1 to 4 weeks.

*   **Prodrome:** Minimal to none, though EM major may present with fever or arthralgias.
*   **Primary Lesion:** The hallmark of the disease is the classic target lesion (or iris lesion). These lesions are usually less than 3 cm in diameter and appear in crops.
*   **Distribution:** Symmetrical, predominantly acral distribution. It typically involves the dorsal hands, dorsal feet, extensor limbs, elbows, knees, palms, and soles. In about 10% of patients, the trunk may be involved. The [[Psoriasis|Koebner phenomenon]] and photoaccentuation may also be observed.
*   **Mucosal Involvement:** 
    *   *EM Minor:* Occurs in 25% of cases and is typically limited to the oral mucosa (e.g., indurated plaques, erosions, or hemorrhagic crusting of the lips).
    *   *EM Major:* Involves multiple mucosal surfaces (oral, ocular, nasal, genital).

##### The Classic Target Lesion
The target lesion is characterized by three distinct concentric zones:
1.  **Central zone:** A central dusky purpura or blister (due to epidermal necrosis).
2.  **Intermediate zone:** A pale, elevated, edematous ring.
3.  **Peripheral zone:** An outer ring of macular erythema.

> [!warning] Diagram Alert
> illustration showing the three concentric zones of a classic target lesion: central dusky purpura, intermediate pale edema, and an outer ring of macular erythema

#### Histopathology
The histopathological features of EM are relatively consistent regardless of the underlying etiology. 
*   **Stratum Corneum:** Normal basket-weave appearance, indicating an acute process.
*   **Epidermis:** Vacuolar interface dermatitis is present. Foci of individual keratinocyte necrosis are prominent and out of proportion to the number of infiltrating lymphocytes.
*   **Dermis:** A largely mononuclear infiltrate is present around the upper dermal vessels and along the dermoepidermal junction. 
*   **Cellular Profile:** Activated T lymphocytes are present, with cytotoxic T cells (suppressor cells) predominating in the epidermis and [[helper T cells]] dominating the dermis. 
*   *Note:* Eosinophils may be present but are rarely prominent, and true [[leukocytoclastic vasculitis]] is absent.

#### Differential Diagnosis

| Feature | Erythema Multiforme | [[Urticaria]] | [[Stevens-Johnson Syndrome\|SJS-TEN Complex]] |
| :--- | :--- | :--- | :--- |
| **Primary Lesion** | 3-zone classic target lesion. | Wheals; if annular, they have a pale center. | Flat, 2-zone atypical target lesions; crinkled surface. |
| **Duration of Lesion** | Fixed; lasts days to weeks. | Evanescent; resolves within 12–24 hours. | Rapid coalescence, blister formation, and denudation. |
| **Bullae / Blisters** | Common in the center of the target. | Absent. | Extensive, flaccid bullae with epidermal peeling. |
| **Distribution** | Acral and symmetrical. | Anywhere on the body. | Starts on face, neck, central trunk; proximal extremities. |
| **Nikolsky Sign** | Negative. | Negative. | Positive. |

#### Treatment
Most cases of Erythema multiforme minor are self-limited, meaning that treatment is predominantly symptomatic.
*   **Symptomatic Care:** Oral lesions can be treated with topical "swish and spit" mixtures containing [[lidocaine]], [[diphenhydramine]], and kaolin. 
*   **Prevention of Recurrences:** For HSV-related EM, daily use of sunscreen and sunscreen-containing lip balm helps prevent UVB-induced HSV reactivation.
*   **Antiviral Suppression:** For frequent HSV-induced recurrences, chronic suppressive doses of oral antivirals ([[valacyclovir]] 1 g/day or [[famciclovir]] 250 mg/day) prevent recurrences in up to 90% of cases. Intermittent or topical antivirals are of minimal benefit.
*   **Refractory Disease:** For patients unresponsive to antiviral suppression, [[dapsone]], [[cyclosporine]], or [[thalidomide]] may be helpful.
*   **Severe Cases:** Systemic corticosteroids can be used for extensive EM; however, because they theoretically risk reactivating HSV, they are best administered concurrently with an antiviral drug.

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
