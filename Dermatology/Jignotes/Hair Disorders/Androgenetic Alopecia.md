---
status: pending
tags: []
subject: Dermatology
topic: Hair Disorders
up: 204
---

# Androgenetic Alopecia

## Androgenetic Alopecia (Male and Female Pattern Hair Loss)

### Definition and Etiology
* Androgenetic alopecia is a common, genetically determined, and androgen-dependent inherited disorder characterized by progressive loss of hair.
* It affects both men and women and is frequently reported in aging individuals.
* The primary underlying mechanism involves the miniaturization of hair follicles, where thick, pigmented terminal hair is progressively transformed and replaced by fine, pale vellus hair.

### Pathophysiology
* Triggered by the binding of [[dihydrotestosterone]] (DHT) to the androgen receptors in the hair follicle.
* The enzyme 5-alpha reductase converts [[testosterone]] into the more potent DHT.
* Elevated DHT levels or increased receptor sensitivity leads to a shortened anagen phase (growth phase) and an increase in the telogen phase (resting phase), eventually causing the follicle to miniaturize.

### Clinical Features
The clinical presentation differs significantly between males and females, though both experience patterned thinning over time.

#### Male Pattern Baldness
* Patterned hair loss predominantly affecting the frontal, temporal, and vertex regions of the scalp.
* Classified using the Hamilton-Norwood grading system (Grades 1-7):
  * *Grades 1-3:* Receding of the frontotemporal hairline.
  * *Grades 4-6:* Progressive thinning at the vertex and further frontal recession.
  * *Grade 7:* The most advanced stage, characterized by a narrow horseshoe-shaped band of sparse hair extending from the anterior ears around the occiput. There is virtually complete hair loss between the frontotemporal and vertex regions.
* > [!warning] Diagram Alert
> Diagram showing the 7 stages of the Hamilton-Norwood grading system for male pattern baldness

#### Female Pattern Baldness
* Typically presents as diffuse hair thinning over the central crown, often initially manifesting as a widening of the central parting.
* Classified using the Ludwig grading system (Grades 1-3):
  * *Grade 1:* Perceptible thinning of hair on the crown, limited in the front by a line situated 1-3 cm behind the frontal hairline.
  * *Grade 2:* Pronounced rarefaction (thinning) of hair on the crown within the Grade 1 area.
  * *Grade 3:* Full baldness (total denudation) within the affected crown area.
* > [!warning] Diagram Alert
> Diagram showing the 3 stages of the Ludwig grading system for female pattern baldness

### Diagnosis
* **Clinical Evaluation:** Visual examination of the scalp is paramount to establish the pattern of hair loss (focal, diffuse, symmetric vs. asymmetric, distribution).
* **Hair pull test:** Usually negative in androgenetic alopecia, which helps differentiate it from active [[telogen effluvium]] or [[alopecia areata]].
* **Laboratory Investigations:** A hormone bio-assay is recommended, particularly in women with signs of hyperandrogenism or [[Polycystic Ovarian Syndrome#Polycystic Ovarian Syndrome|Polycystic Ovarian Syndrome]] (Polycystic Ovarian Syndrome). Key tests include:
  * Serum testosterone
  * [[Follicle-stimulating hormone]] (FSH)
  * [[Luteinizing hormone]] ([[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]])
  * [[Prolactin]]
* **Wood's light examination:** May serve as a useful adjunct in the clinical workup.

### Differential Diagnosis

| Feature | Androgenetic Alopecia | Telogen Effluvium | Alopecia Areata |
| :--- | :--- | :--- | :--- |
| **Pattern** | Focal balding pattern (Hamilton/Norwood for men, Ludwig for women) | Generalized | Patchy, with abrupt bare patches |
| **Onset** | Gradual onset and progression | Abrupt onset; triggered by systemic stressors | Abrupt onset; often waxes and wanes with relapses |
| **Shedding**| Minimal | Prominent | Prominent |
| **Pull Test**| Usually negative | Positive; yields telogen hairs | Positive; yields dystrophic anagen hairs and telogen hairs |

### Treatment and Management

> **Mnemonic for AGA Management: F-M-P-H** *(Follicles Must Produce Hair)*
> * **F**inasteride
> * **M**inoxidil
> * **P**latelet-rich plasma
> * **H**air transplantation

#### General Measures
* **Scalp Preparation:** Degreasing the hair and affected scalp using detergents like [[cetrimide]] (20% in isopropyl alcohol). Foaming suds should be generated and carefully rinsed.
* **[[Ketoconazole]] Wash:** The scalp can be further prepared with a ketoconazole 2% solution (or combined with zinc pyrithione 1%). Apply and soak for 3-5 minutes before rinsing thoroughly to optimize the scalp for subsequent topical therapies.

#### Topical Therapy
* **Minoxidil:** A potassium channel opener that directly stimulates hair follicles.
  * *Mechanism:* Increases the duration of the anagen phase and enlarges miniaturized, suboptimal follicles.
  * *Dosage:* 2% solution for females, 5% solution for males.
  * *Application:* Apply 1 mL twice daily to the dried, affected scalp (do not exceed 2 mL/day total).
  * *Timeline:* May require 4 months or longer before evidence of hair growth is apparent.
  * *Relapse:* Hair loss relapses to its original appearance within 3 to 4 months if treatment is discontinued.
  * *Contraindications:* Avoid in children <14-18 years, pregnant/lactating mothers, and use with caution in adults >65 years (safety not fully established).

#### Systemic Therapy
* **[[5-Alpha Reductase Inhibitors|Finasteride]]:** An oral antiandrogen medication indicated for male pattern baldness (and post-menopausal women in specific off-label scenarios).
  * *Mechanism:* A specific 5-alpha reductase inhibitor that blocks the conversion of testosterone to dihydrotestosterone (DHT).
  * *Dosage:* 1 mg per day orally.

#### Procedural/Surgical Treatments
* **Platelet-rich plasma (PRP) therapy:** Utilizes growth factors derived from the patient's own [[platelets]], which are injected directly into the scalp to stimulate hair growth.
* **Hair transplantation:** A surgical option for end-stage, permanent hair loss with a poor response to medical therapy.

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
