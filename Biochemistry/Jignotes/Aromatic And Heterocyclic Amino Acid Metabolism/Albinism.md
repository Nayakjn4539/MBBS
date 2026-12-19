---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 520
---
# Albinism

### Overview of Albinism
Albinism (from the Greek word *albino* meaning white) represents a group of [[inborn errors of metabolism]] involving the aromatic amino acid [[tyrosine]]. It is characterized by a partial or complete failure to synthesize the pigment [[melanin]]. 

*   **Incidence:** Affects approximately 1 in 20,000 individuals.
*   **Inheritance:** Primarily follows an autosomal recessive inheritance pattern, though it can also be autosomal dominant or X-linked depending on the subtype.

> [!warning] Diagram Alert
> Biochemical pathway of Melanin synthesis from Tyrosine highlighting the enzymatic block at Tyrosinase

### Biochemical Defect and Pathogenesis
The synthesis of melanin occurs within specialized pigment-forming cells known as melanocytes present in the skin, hair bulbs, and eyes. The most common and severe cause of albinism is a deficiency or absence of the copper-containing enzyme tyrosinase. 

Without functional tyrosinase, the body cannot convert tyrosine into 3,4-dihydroxyphenylalanine (DOPA) and subsequently into dopaquinone, completely halting the production of melanin.

While tyrosinase deficiency is the classic cause, albinism can also result from multiple other pathogenic mechanisms:
1.  Absolute deficiency or lack of the enzyme tyrosinase.
2.  Decrease in the total number of melanosomes within the melanocytes.
3.  Impairment in the actual melanin polymerization process.
4.  Lack of the necessary protein matrix inside melanosomes.
5.  Limitation of substrate (tyrosine) availability to the melanocytes.
6.  Presence of endogenous inhibitors blocking tyrosinase activity.

### Classification of Albinism
Albinism comprises a spectrum of clinical syndromes based on the degree of hypopigmentation and the specific tissues affected.

#### I. Oculocutaneous Albinism (OCA)
This is the generalized form of albinism involving a lack of pigment in the skin, hair, and eyes. It is subdivided based on tyrosinase activity:
*   **OCA-1 (Tyrosinase-Negative Albinism):** The most severe form where tyrosinase is completely absent. Patients have complete lack of melanin, milky white skin, and white hair.
*   **OCA-2 (Tyrosinase-Positive Albinism):** The most common type of albinism. The enzyme is present, but melanocytes cannot produce melanin effectively due to other defects (such as defective uptake of tyrosine by melanocytes). 
*   **OCA-3:** Also known as Rufous or red OCA.

#### II. Ocular Albinism
This form exclusively involves the eyes lacking melanin, while the skin and hair remain normally pigmented. 
*   Can exhibit X-linked inheritance (e.g., Nettleship-Falls type) making it more common in males.

#### III. Localized Albinism
Lack of pigment confined to specific distinct areas of the body (e.g., piebaldism).

### Differentiating Tyrosinase-Negative vs. Tyrosinase-Positive Albinism

| Feature | Tyrosinase-Negative Albinism (OCA-1) | Tyrosinase-Positive Albinism (OCA-2) |
| :--- | :--- | :--- |
| **Visual Pigment** | Completely lacks visual pigment. | Possesses some visual pigment. |
| **Hair Color** | White. | Ranges from white-yellow to light tan. |
| **Melanosomes** | Melanocytes contain completely unpigmented melanosomes. | Melanocytes contain lightly pigmented melanosomes. |
| **Hair Bulb Test** | Hair bulbs fail to convert added tyrosine to pigment *in vitro*. | Hair bulbs can convert added tyrosine to eumelanin *in vitro*. |

### Clinical Manifestations
The manifestations are predominantly due to the loss of the protective and structural functions of melanin against ultraviolet radiation.

*   **Dermatological Findings:**
    *   Skin is pale or milky white.
    *   Extreme sensitivity to bright light and UV radiation; patients suffer sunburns easily.
    *   Markedly increased risk of skin cancer (such as [[melanoma]] and [[squamous cell carcinoma]]).
*   **Ophthalmological Findings:**
    *   [[Iris]] may appear gray, pale, pink, or red due to the lack of pigment allowing the reflection of underlying blood vessels.
    *   Ocular fundus is hypopigmented.
    *   Severe photophobia (extreme intolerance to light).
    *   [[Nystagmus]] (rapid, involuntary eye movements).
    *   Decreased visual acuity, which may present as functional blindness.
*   **Hair:**
    *   Hair is characteristically white or blonde.

*Note: Despite severe visual defects, albinism generally does not cause intellectual disability and does not affect the overall lifespan of the individual.*

### Treatment and Management
There is no definitive cure for the genetic defect in albinism. Management is highly conservative and protective:
*   Strict avoidance of prolonged, direct exposure to sunlight.
*   Use of protective clothing and high SPF sunscreens to prevent sunburn and mitigate the high risk of skin cancer.
*   Ophthalmological support to protect eyes from direct sunlight and correct visual acuity.

---
**Mnemonic to remember the features of Albinism: ALBINO**
*   **A** - **A**utosomal recessive inheritance (primarily)
*   **L** - **L**ight sensitivity (Photophobia & sunburns)
*   **B** - **B**lindness (Functional) / **B**londe to white hair
*   **I** - **I**ncreased risk of skin cancer
*   **N** - **N**ystagmus 
*   **O** - **O**culocutaneous and **O**cular types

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
