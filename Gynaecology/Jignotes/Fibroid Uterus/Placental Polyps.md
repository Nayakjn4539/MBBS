---
status: pending
tags: []
subject: Gynaecology
topic: Fibroid Uterus
up: 103
---

# Placental Polyps

### Placental Polyp

**Definition**
A placental polyp is a localized mass of retained tissue derived from the placenta (specifically chorionic villi) that remains attached to the uterine wall following an abortion (miscarriage) or term delivery. It undergoes organization by blood clots and fibrin deposition, forming a polypoid structure that projects into the uterine cavity.

**Etiopathogenesis**
*   **Origin:** It arises from retained products of conception (RPOC) after an incomplete abortion or parturition.
*   **Mechanism:**
    1.  A fragment of placental tissue retains its attachment to the decidua basalis.
    2.  This tissue receives blood supply from the uterine wall.
    3.  Layers of blood clot (thrombus) and fibrin deposit around the retained villi.
    4.  The mass organizes and regenerates a surface epithelium, forming a pedunculated or sessile mass resembling a polyp.
*   **Histopathology:** Microscopic examination reveals "ghost villi" or degenerated chorionic villi surrounded by organized blood clots and inflammatory cells.

> [!warning] Diagram Alert
> Illustration showing a cross-section of the uterus with a placental polyp protruding into the cavity, consisting of a central core of placental tissue surrounded by layered blood clots

**Clinical Features**
*   **History:** The patient typically gives a history of a recent pregnancy event, such as:
    *   [[Medical Termination of Pregnancy (MTP)]] (MTP).
    *   Spontaneous [[abortion]].
    *   Full-term delivery.
*   **Symptoms:**
    *   **Irregular Vaginal Bleeding:** This is the hallmark symptom. The bleeding may be intermittent, varying from spotting to profuse hemorrhage.
    *   **Subinvolution:** The uterus may remain larger than expected for the post-pregnancy interval.
    *   **Discharge:** Occasional foul-smelling vaginal discharge if secondary infection supervenes.

**Differential Diagnosis**
It is crucial to differentiate a placental polyp from other uterine masses, particularly in the context of a fibroid uterus.

| Feature | Placental Polyp | Submucous Fibroid (Fibroid Polyp) | Endometrial Polyp |
| :--- | :--- | :--- | :--- |
| **Origin** | Retained products of conception (placenta) | Uterine smooth muscle (myometrium) | Overgrowth of endometrium |
| **History** | Recent pregnancy/abortion | Long-standing history, often nulliparous or multiparous | No specific relation to recent pregnancy |
| **Consistency** | Soft and friable | Firm to hard | Soft |
| **Vascularity** | Variable; may have a feeder vessel | Highly vascular (whorled pattern) | Vascular core |
| **HCG Levels** | May be slightly positive or negative (depending on chronicity) | Negative | Negative |
| **Malignant Potential** | Rare (Choriocarcinoma) | Rare (Leiomyosarcoma) | Rare (Adenocarcinoma) |

**Diagnosis**
*   **Pelvic Examination:** The uterus may be subinvoluted (bulky). The cervical os may be open or closed.
*   **Serum Beta-hCG:** Levels may be low positive or negative. If markedly elevated, suspect [[gestational trophoblastic disease]].
*   **Ultrasonography (USG):**
    *   Appears as a hyperechoic or heterogeneous mass within the endometrial cavity.
    *   **Color Doppler:** May show blood flow within the stalk (feeder vessel), distinguishing it from avascular clots.
*   **Hysteroscopy:** Allows direct visualization. The polyp appears as a reddish, friable mass. It aids in differentiating from a submucous fibroid, which appears pale and smooth with surface vessels.
*   **Histopathology:** Essential for confirmation. It rules out [[gestational trophoblastic neoplasia]] (GTN).

**Complications**
*   **Secondary Postpartum Hemorrhage ([[Postpartum Hemorrhage|PPH]]):** Can cause sudden and severe bleeding days to weeks after the pregnancy event.
*   **Infection:** The necrotic tissue acts as a nidus for infection, potentially leading to endometritis or [[pelvic inflammatory disease]].
*   **Malignant Transformation:** Rarely, a placental polyp may undergo malignant change into [[choriocarcinoma]] [Source: Sakshi Arora Gynae].

**Management**
*   **Surgical Evacuation:**
    *   **Dilatation and Curettage ([[Dilatation and Curettage#Dilatation and Curettage|Dilatation and Curettage]]):** Traditionally used, but care must be taken to avoid uterine perforation, as the uterine wall may be soft.
    *   **Hysteroscopic Resection:** The gold standard. It allows for direct visualization and targeted removal of the polyp while preserving the surrounding healthy endometrium.
*   **Antibiotics:** Prophylactic antibiotics are administered to prevent or treat infection.
*   **Follow-up:** Monitor beta-hCG levels if they were elevated prior to the procedure to ensure they return to undetectable levels, ruling out persistent trophoblastic disease.

**Mnemonic for Types of Uterine Polyps and their Malignant Potential**
**"Endo Adeno, Fibro Sarco, Placenta Chorio"**
*   **Endo**metrial polyp $\rightarrow$ **Adeno**carcinoma
*   **Fibro**id polyp $\rightarrow$ **Sarco**ma
*   **Placenta**l polyp $\rightarrow$ **Chorio**carcinoma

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
