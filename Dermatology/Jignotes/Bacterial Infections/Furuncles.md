---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 48
---

# Furuncles

### Furuncle (Boil)

#### Definition and Etiology
A furuncle (commonly known as a boil) is a deep-seated purulent bacterial infection of the skin and is classified as a follicular pyoderma. 
*   **Target structures:** The infection deeply involves the hair follicle, the perifollicular area, and the adjacent contiguous tissues.
*   **Causative organism:** It is predominantly caused by *[[Staphylococcus aureus]]*.

#### Clinical Features and Pathogenesis
*   **Evolution:** It begins as a red, indurated, and exquisitely painful deep-seated nodule centered around a hair follicle. 
*   **Maturation:** The lesion remains tense for 1 to 2 days before softening. A characteristic yellowish pus point forms at the summit of the nodule.
*   **Resolution:** The furuncle may rupture spontaneously, discharging a core of necrotic tissue and purulent exudate.
*   **Sites of Predilection:** Usually arises in hairy areas that are exposed to maceration and friction. Common locations include the buttocks, neck, face, axillae, and thighs.

> [!warning] Diagram Alert
> cross-section of skin showing the progression of a staphylococcal infection from superficial folliculitis to a deep-seated furuncle, and finally coalescing into a multi-headed carbuncle

#### Predisposing Factors and Chronic Furunculosis
While isolated boils can happen in healthy individuals, recurrent or severe cases are linked to specific risk factors:
*   **Systemic Conditions:** Uncontrolled *[[diabetes mellitus]]* is the most common underlying systemic association. 
*   **Chronic Furunculosis:** This refers to recurrent episodes of boils. Surprisingly, an underlying predisposing disease is usually *absent* in these patients. Instead, recurrent outbreaks are driven by autoinoculation and intrafamilial spread among colonized individuals.
*   **Bacterial Carriage:** The nasal carrier state of *Staphylococcus aureus* strongly predisposes patients to chronic furunculosis. The skin surface near the boils (especially if there are abrasions or eczematous changes), the perineal area, and intertriginous areas serve as additional reservoirs for colonization.

#### Treatment and Management

Management is dictated by the severity of the infection, ranging from conservative local measures to systemic therapy and surgery.

**Mnemonic for Furuncle Management:** **HAIR**
*   **H**ot compresses (fomentation)
*   **A**ntibiotics (topical or systemic)
*   **I**ncision & drainage
*   **R**educe carriage (for chronic/recurrent cases)

| Treatment Modality | Specific Agents / Interventions | Indications / Remarks |
| :--- | :--- | :--- |
| **Conservative / Local** | Moist hot fomentation | First-line supportive measure to encourage localization and pointing of the abscess. |
| **Topical Antibacterials** | [[Mupirocin]], [[fusidic acid]], or ozenoxacin | Appropriate for mild, localized, and few lesions. |
| **Systemic Antibiotics** | [[Cloxacillin]], cephalexin, [[ampicillin]], or [[erythromycin]] (250–500 mg 4 times/day); or flucloxacillin | Indicated when lesions are multiple, widespread, or accompanied by systemic signs. |
| **Surgical Intervention** | Incision and drainage (I&D); surgical debridement | Necessary for mature, fluctuant lesions containing loculated pus. |
| **Underlying Disease** | [[Insulin]] therapy | Critical for strict glycemic control in patients with comorbid diabetes mellitus. |

**Management of Chronic (Recurrent) Furunculosis**
To stop the cycle of reinfection, the carrier state must be eradicated. This is achieved by:
*   Applying topical mupirocin intranasally and to the [[perineum]].
*   Administering systemic [[rifampicin]] (600 mg daily on an empty stomach for 7–10 days).

*Note: A deeper, necrotizing infection that involves several adjacent, contiguous hair follicles and drains through multiple sinuses is termed a [[Carbuncles|carbuncle]] (essentially an aggregation of furuncles).*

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
