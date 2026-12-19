---
status: pending
tags: []
subject: Obstetrics
topic: Prolonged Labor, Obstructed Labor, Dystocia Caused By Fetal Anomalies
up: 195
---

# Neural tube Defects

### Neural Tube Defects (NTD)

**Overview**
Neural tube defects (NTDs) represent the second most common class of birth defects, following cardiac anomalies, with a reported frequency of approximately 0.9 per 1000 births. They arise due to the failure of the neural tube to close properly during embryonic development. 
The vast majority (95%) of NTDs are comprised of [[anencephaly]] and [[Neural Tube defects|spina bifida]], while the remaining 5% are accounted for by encephalocele. 

**Risk Factors and Etiology**
*   **Socioeconomic Status:** More prevalent in lower socioeconomic groups.
*   **Genetic Factors:** Associated with multifactorial inheritance and specific genetic mutations, such as the MTHFR mutation (677C→T).
*   **Recurrence Risk:** The risk of recurrence after having one affected child is approximately 4%.
*   **Nutritional Deficiencies:** Maternal folic acid deficiency is a major preventable cause.

**Major Types of Neural Tube Defects**
*   **Anencephaly:** Characterized by the absence of the cranial vault and forebrain. It is a lethal anomaly. It is frequently associated with [[polyhydramnios]] because the fetus is unable to swallow amniotic fluid normally. During labor, it commonly presents as a [[face presentation]].
*   **Spina Bifida:** A congenital open vertebral defect. It can present as a meningocele (herniation of meninges only) or a myelomeningocele (herniation of both meninges and spinal cord nerve roots). It is often associated with the Arnold-Chiari II malformation and [[hydrocephalus]].
*   **Encephalocele:** Herniation of the meninges and brain tissue through a defect in the skull.

**Prenatal Screening and Diagnosis**
*   **Screening with Maternal Serum Alpha-Fetoprotein (MSAFP):** Screening for prenatal diagnosis should be offered to all pregnancies. MSAFP estimation is ideally done between 15–18 weeks (best at 16 weeks). A value of 2.5 Multiples of the Median (MOM), adjusted for maternal age, is taken as the cut-off point. Elevated levels can detect 85% of all open NTDs. 
*   **Diagnostic Markers:** The best biochemical marker for an open NTD is amniotic fluid acetylcholinesterase. Its presence helps distinguish open NTDs from ventral wall defects (like omphalocele or gastroschisis), which may also have elevated AFP but normal acetylcholinesterase levels.
*   **[[Ultrasonography]] (Investigation of Choice):** 
    *   **Anencephaly:** Can be diagnosed as early as 10 weeks, but the best time for diagnosis is at or beyond 14 weeks. Characterized by the absence of the calvarium.
    *   **Spina Bifida:** Diagnosis is supported by specific cranial ultrasound signs:
        *   **Lemon sign:** A concave deformity or scalloping of the frontal bones.
        *   **Banana sign:** Downward displacement and flattening of the posterior cerebellar surface, giving it a crescentic or banana-like appearance.
        *   Obliteration of the cisterna magna and ventriculomegaly may also be observed.

**Obstetrical Complications and Dystocia**
In the context of labor, NTDs can lead to several severe complications:
*   **Malpresentation:** Fetuses with anencephaly often adapt poorly to the lower uterine segment and cervix, frequently leading to face presentation or other malpresentations.
*   **Polyhydramnios:** The excessive accumulation of amniotic fluid (especially with anencephaly) can cause uterine overdistension, leading to [[preterm labor]], premature rupture of membranes, and [[uterine inertia]].
*   **[[Obstructed Labor]]:** If spina bifida is accompanied by severe hydrocephalus, the pathologically enlarged fetal head can cause [[cephalopelvic disproportion]] and obstructed labor.

**Prevention and Management**
*   **Prevention:** Folic acid supplementation is critical. The normal requirement in pregnancy is 400 micrograms (0.4 mg) per day. However, for a woman with a previous history of a child with a neural tube defect, the required prophylactic dose is 4 mg per day.
*   **Fetal Surgery for Spina Bifida:** Myelomeningocele is the first nonlethal birth defect for which fetal surgery has been offered. The Management of Myelomeningocele Study (MOMS) demonstrated that prenatal repair of the defect leads to a reversal of the hindbrain herniation (Arnold-Chiari II malformation) and significantly reduces the need for postnatal ventriculoperitoneal shunt placement compared to postnatal repair.
*   **Mode of Delivery:** If severe hydrocephalus is present, [[cesarean section]] or specific decompressive procedures (like cephalocentesis or [[craniotomy]] for a dead fetus) may be required to relieve the dystocia and prevent [[uterine rupture]].

> [!warning] Diagram Alert
> Flowchart detailing the screening and diagnostic pathway for Neural Tube Defects starting from MSAFP screening to Ultrasound confirmation and Amniocentesis for Acetylcholinesterase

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
