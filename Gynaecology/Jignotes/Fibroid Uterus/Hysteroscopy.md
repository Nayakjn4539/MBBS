---
status: pending
tags: []
subject: Gynaecology
topic: Fibroid Uterus
up: 104
---
# Hysteroscopy in Fibroid Uterus

Hysteroscopy is considered the **gold standard** for the evaluation and management of intrauterine pathology, particularly submucous fibroids. It offers the advantage of direct visualization of the uterine cavity and the ability to perform simultaneous therapeutic interventions (biopsy or resection).

#### Diagnostic Hysteroscopy for Fibroids

**Indications:**
*   Evaluation of abnormal uterine bleeding (AUB) unresponsive to medical therapy.
*   Evaluation of infertility or recurrent pregnancy loss suspected to be caused by cavity-distorting lesions.
*   Confirmation of findings from transvaginal ultrasonography (TVS) or hysterosalpingography (HSG).
*   Distinguishing submucous fibroids from [[endometrial polyps]].

**Timing:**
*   Ideally performed in the **early proliferative phase** (just after menstruation) when the endometrium is thin, allowing for optimal visualization.

**Hysteroscopic Appearance of Fibroids:**
*   **Color:** Usually pale or off-white.
*   **Contour:** Smooth, firm, and spherical.
*   **Vascularity:** Surface blood vessels may be seen, but they generally lack the prominent vascular pattern seen in polyps or malignancy.
*   **Differentiation:**
    *   **Submucous Fibroid:** Pale, smooth contour, no surface epithelium changes, firm consistency.
    *   **Endometrial Polyp:** Red/pink, soft, often moves with irrigation fluid, may have cystic spaces.

> [!warning] Diagram Alert
> Drawing showing the hysteroscopic view of a submucous fibroid projecting into the uterine cavity versus a pedunculated polyp

#### Classification of Submucous Fibroids (Pre-operative Assessment)

Proper classification is critical for determining the feasibility of hysteroscopic myomectomy. The **Wamsteker classification**, adopted by **FIGO (STEPW classification)**, is used.

| FIGO Type | Description | Hysteroscopic Resectability |
| :--- | :--- | :--- |
| **Type 0** | Pedunculated intracavitary; **100%** of the fibroid is within the cavity. | Easily resectable. |
| **Type 1** | Sessile; **<50%** is intramural (intra-myometrial extension). | Resectable (may require skill). |
| **Type 2** | Sessile; **≥50%** is intramural. | Difficult; often requires 2-stage procedure or abdominal approach. |

*Note: The number refers to the percentage of the fibroid *buried* in the wall. 0 = 0% buried; 1 = <50% buried; 2 = >50% buried.*

**Diagnostic Accuracy Comparison:**
*   **Magnetic Resonance Imaging (MRI):** Highest sensitivity (100%) and specificity (91%) for mapping fibroid location relative to the myometrium.
*   **Saline Infusion Sonography (SIS):** High sensitivity (90%) and specificity (89%); comparable to hysteroscopy for intracavitary lesions.
*   **Hysteroscopy:** Sensitivity (82%), Specificity (87%); allows direct biopsy/treatment.

#### Operative Hysteroscopy (Hysteroscopic Myomectomy)

**Indications:**
*   Symptomatic Type 0 and Type 1 submucous fibroids.
*   Selected small Type 2 fibroids (usually <4–5 cm).
*   Fibroids causing menorrhagia or infertility.

**Pre-operative Preparation:**
1.  **[[GnRH Agonists]]:**
    *   Administered for 2–3 months pre-operatively.
    *   **Benefits:** Shrinks fibroid size, thins the endometrium (improves visibility), and corrects preoperative anemia.
    *   **Drawback:** May make cervical dilation more difficult.
2.  **Cervical Priming:**
    *   Use of [[Misoprostol]] (prostaglandin E1 analogue) or Laminaria tent to facilitate cervical dilation and reduce the risk of cervical laceration or [[uterine perforation]].

**Surgical Techniques:**
*   **Resectoscope (Slice and Dice):** Uses a wire loop electrode to shave the fibroid into chips.
*   **Hysteroscopic Morcellator:** Mechanical device that cuts and aspirates tissue simultaneously (improves visibility by removing debris).
*   **Vaporization:** Using high-wattage electrodes to vaporize tissue (reduces the need to remove chips but destroys tissue for pathology).

**Distention Media:**
Continuous flow of fluid is required to distend the uterus. The type of fluid depends on the energy source used.

| Electrode Type | Distention Media | Potential Complication |
| :--- | :--- | :--- |
| **Monopolar** | Non-conducting fluids (1.5% [[Glycine]], 5% Sorbitol, [[Mannitol]]) | **[[Hyponatremia]]**, Hypo-osmolality, Cerebral edema (TURP syndrome) |
| **Bipolar** | Conducting fluids (Isotonic Normal Saline, Ringer's Lactate) | **Fluid Overload**, Pulmonary Edema, Congestive Heart Failure |

*   **Fluid Deficit Monitoring:** Crucial during surgery.
    *   For hypotonic fluids (Glycine): Stop if deficit >1000 mL.
    *   For isotonic fluids (Saline): Stop if deficit >2500 mL (in healthy patients).

#### Complications of Hysteroscopic Myomectomy

1.  **Uterine Perforation:** Most common complication. Risk increases with Type 2 fibroids or difficult cervical dilation.
2.  **Fluid Overload/Electrolyte Imbalance:**
    *   **TURP Syndrome:** Caused by rapid absorption of hypotonic distention media (Glycine). Features include nausea, vomiting, confusion, bradycardia, and cerebral edema.
    *   **Management:** Stop procedure, diuretics ([[Furosemide]]), correction of hyponatremia.
3.  **Hemorrhage:** Usually managed by coagulation or balloon tamponade.
4.  **Gas Embolism:** Rare but fatal; caused by air entry or CO2 embolus (if CO2 used for diagnostic, though rarely used for operative).
5.  **Incomplete Resection:** Often seen in large or Type 2 fibroids; may require a second-stage procedure once the residual fibroid is pushed into the cavity by myometrial contractions.
6.  **Infection:** Endometritis (rare).

#### Contraindications to Hysteroscopy

*   Viable intrauterine pregnancy.
*   Active pelvic infection ([[Pelvic Inflammatory Disease|PID]], [[herpes simplex virus]]).
*   Known [[Carcinoma of Cervix|cervical cancer]] or [[endometrial cancer]] (relative—risk of seeding).
*   Heavy uterine bleeding (obscures vision—relative contraindication).

> [!warning] Diagram Alert
> Flowchart showing the management algorithm for Submucous Fibroid. Diagnosis -> Classification (Type 0/1/2) -> If Type 0/1: Hysteroscopic resection. If Type 2 and large: GnRH agonist + 2-stage resection or Abdominal approach.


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
