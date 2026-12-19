---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 928
---

# Seborrheic Dermatitis

*Disclaimer: The provided sources exclusively mention Seborrheic Dermatitis as a manifestation of Riboflavin deficiency. The extensive histopathological, etiological, and clinical details provided below are drawn from outside of the given sources to give you a complete, exam-ready answer. You may want to independently verify this external information.*

### Seborrheic Dermatitis

Seborrheic Dermatitis is a common, chronic, and relapsing inflammatory skin disorder (dermatosis) that predominantly affects sebum-rich areas of the body. 

#### Aetiology and Pathogenesis
The exact pathogenesis is multifactorial, involving a complex interplay between endogenous and exogenous factors:
*   **Nutritional Deficiencies:** It can manifest as a prominent mucocutaneous lesion secondary to Riboflavin deficiency (Vitamin B2 deficiency), typically presenting alongside cheilosis, angular stomatitis, and glossitis.
*   **Fungal Colonization:** *[[Malassezia Furfur|Malassezia]]* species (a lipophilic commensal yeast) plays a central role. These yeasts metabolize sebum into free fatty acids, which trigger an inflammatory cascade in susceptible individuals. 
*   **Host Immunity:** An abnormal localized immune response rather than an absolute overgrowth of the fungus is responsible for the tissue damage.
*   **Systemic Associations:** Severe or refractory cases are highly associated with immunosuppression (e.g., [[HIV  AIDS\|HIV infection]]) and neurological disorders (e.g., [[Parkinson's Disease|Parkinson disease]]).

> [!warning] Diagram Alert
> Flowchart demonstrating the interplay of increased sebum production, Malassezia colonization, cleavage of lipids into free fatty acids, and the subsequent epidermal inflammatory response

#### Clinical Features (Gross Morphology)
*   **Predilection Sites:** Areas with a high density of [[sebaceous glands]], including the scalp, face (nasolabial folds, eyebrows, glabella), chest (presternal area), and upper back.
*   **Lesion Morphology:** Presents as well-demarcated erythematous plaques covered with characteristic **yellow, greasy scales**.
*   **Variants:** 
    *   **Dandruff:** The mildest, non-inflammatory form restricted to the scalp.
    *   **Cradle Cap:** A self-limiting variant seen in infants, presenting as thick, yellow crusts on the scalp.

#### Histopathology (Microscopic Features)
The microscopic appearance varies depending on whether the lesion is in the acute or chronic stage:
1.  **Epidermal Changes:**
    *   **Spongiosis:** Mild to moderate intercellular edema within the [[epidermis]], which is a hallmark of eczematous processes.
    *   **Acanthosis:** Epidermal hyperplasia with elongation of the rete ridges (more prominent in chronic lesions).
    *   **Parakeratosis:** Retention of nuclei in the stratum corneum. 
    *   **Follicular Lipping:** A highly characteristic finding where parakeratosis and focal collections of [[Leukocyte Classification#Neutrophils|neutrophils]] accumulate at the ostia (openings) of hair follicles.
2.  **Dermal Changes:**
    *   **Inflammatory Infiltrate:** A superficial, perivascular infiltrate composed predominantly of [[lymphocytes]] and [[macrophages]].
    *   **Dermal Edema:** Mild swelling in the papillary dermis.

> [!warning] Diagram Alert
> Microscopic cross-section of skin showing mild spongiosis, parakeratotic scaling with neutrophils plugging a follicular ostium, and a superficial perivascular lymphocytic infiltrate

#### Differential Diagnosis

| Feature | Seborrheic Dermatitis | [[Psoriasis]] |
| :--- | :--- | :--- |
| **Scales** | Yellow, greasy, loosely attached | Silvery, dry, firmly adherent |
| **Neutrophil location** | Ostia of hair follicles (Follicular lipping) | Stratum corneum (Munro microabscesses) |
| **[[Psoriasis\|Auspitz sign]]** | Negative | Positive (bleeding upon scale removal) |
| **Spongiosis** | Present (mild to moderate) | Absent or minimal |

#### Mnemonic for Seborrheic Dermatitis
To remember the key exam points, use the mnemonic **GREASY**:
*   **G**lands (Associated with active sebaceous glands)
*   **R**iboflavin deficiency association
*   **E**rythematous plaques with yellow scales
*   **A**reas affected (Scalp, sternum, face, folds)
*   **S**pongiosis and superficial infiltrates
*   **Y**east (*Malassezia*) drives the pathogenesis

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
