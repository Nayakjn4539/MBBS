---
status: pending
tags: []
subject: Obstetrics
topic: Gynecological Disorders In Pregnancy
up: 147
---

# Fibroid in Pregnancy

#### Overview
**Uterine fibroids** (also known as myomas, leiomyomas, or [[fibromyomas]]) are well-circumscribed, benign smooth muscle tumors arising from the uterine myometrium. They are the most common benign tumors encountered in women of reproductive age. During pregnancy, most myomas are diagnosed incidentally on routine [[ultrasonography]], particularly when the uterus appears irregularly enlarged or is disproportionately larger than the gestational age.

---

#### Effects of Pregnancy on Fibroids
The physiological and hormonal changes of pregnancy can impact existing fibroids in several ways:
*   **Size Changes**: Contrary to popular belief, most fibroids do not significantly increase in size during pregnancy.
*   **Vascularity**: The vascularity of the fibroid is massively increased during pregnancy due to the effects of elevated maternal [[estrogen]] levels.
*   **Degeneration**: The most significant and classic complication is **red degeneration** (also known as carneous degeneration), which affects about 5–10% of pregnant women with myomas.
*   **Infection**: Myomas rarely become infected during the antenatal period. However, when infection does occur, it is most frequent during the puerperium (postpartum period), especially if the tumor is located immediately adjacent to the placental implantation site.

---

#### Effects of Fibroids on Pregnancy
Fibroids can alter the normal course of pregnancy, depending on their size, number, and anatomical location:
*   **Abortions and Infertility**: The **submucous fibroid** is the most common type associated with causing infertility and spontaneous abortions.
*   **Preterm Labor**: Inflammation resulting from an infarcted or degenerating myoma can stimulate the myometrium and provoke [[preterm labor]].
*   **Uterine Size Discrepancy**: The presence of fibroids can cause the uterus to appear disproportionately larger than the calculated period of [[amenorrhea]] (dates).
*   **Fetal Effects**: Occasionally, large or strategically placed fibroids can restrict the intrauterine environment, potentially leading to fetal postural deformity or fetal compression syndrome.

---

#### Red Degeneration (Carneous Degeneration)
This is a unique, acute, and aseptic complication of fibroids seen almost exclusively during pregnancy.

**Timing and Pathogenesis**
*   It typically occurs during the mid-trimester (between 12 and 22 weeks of gestation) or during the puerperium.
*   The exact cause is obscure, but it is believed that rapid growth leads to the tumor outgrowing its blood supply. This results in the [[thrombosis]] of the blood vessels supplying the tumor, followed by subacute [[Tissue Necrosis|necrosis]], [[infarction]], and hemorrhage within the decidual space of the myoma.

**Pathology**
*   **Gross Appearance**: The cut surface of the myoma is homogenous, loses its typical whorled pattern, and looks like raw meat. It is diffusely stained red, purple-red, or salmon-pink due to thrombosis and hemorrhage. 
*   **Odor**: It may develop a peculiar fishy odor due to secondary infection by coliform organisms.

**Clinical Features**
*   Acute onset of focal [[Chronic abdominal pain|abdominal pain]] and rigidity over the tumor.
*   Constitutional symptoms such as malaise and vomiting.
*   Low-grade fever (slight rise in temperature).
*   Tachycardia (rapid pulse).

**Investigations**
*   **Blood count**: Shows moderate leucocytosis.
*   **ESR**: Raised ESR (ESR).
*   **Imaging**: Ultrasonography is the investigation of choice to confirm the diagnosis and distinguish it from other adnexal or uterine pathologies.

**Differential Diagnosis**
Red degeneration can mimic acute abdominal emergencies. It must be differentiated from:
*   [[Acute appendicitis]]
*   Twisted ovarian cyst (torsion)
*   Pyelitis / [[Pyelonephritis]]
*   Placental abruption (accidental hemorrhage)
*   Ureteral stone

**Management of Red Degeneration**
*   **Conservative Approach**: Treatment is strictly conservative. 
*   **Rest**: The patient is admitted and put on bed rest.
*   **Medications**: [[Teratology and prescribing in pregnancy#Analgesics|Analgesics]] and sedatives are administered to relieve pain. Antibiotics may be given if a secondary infection is suspected.
*   **Prognosis**: The acute symptoms are self-limiting and usually clear off within 3 to 10 days, after which the pregnancy proceeds uneventfully.
*   *Surgical Warning*: If a laparotomy is mistakenly performed due to an incorrect diagnosis (e.g., suspected acute appendicitis), the abdomen should be closed without doing anything to the fibroid.

---

#### Obstetric Management and Delivery
*   **Antenatal Care**: Fibroids during pregnancy are managed expectantly with routine clinical and sonographic surveillance. 
*   **Delivery Mode**: Most women can undergo a normal vaginal delivery. However, a [[cesarean section]] may be required for standard obstetric indications or if a large fibroid in the lower uterine segment obstructs the birth canal or prevents head engagement.

**[[Myomectomy#Myomectomy|Myomectomy]] During Cesarean Section**
*   **General Rule**: A myomectomy should **never** be routinely contemplated or performed during a cesarean delivery.
*   **Reason**: Due to the massive estrogen-induced increase in vascularity during pregnancy, attempting to enucleate a fibroid can lead to intractable, life-threatening hemorrhage.
*   **Exceptions**: The only scenarios where removal is acceptable during a cesarean section are:
    1.  A **pedunculated subserous myoma**, which can be easily clamped, ligated, and removed.
    2.  Myomas located in the lower uterine segment that are directly in the line of the uterine incision, preventing safe fetal extraction or uterine closure.

> [!warning] Diagram Alert
> Flowchart detailing the diagnostic workup, differential diagnosis, and conservative management pathway of a pregnant patient presenting with acute abdominal pain and a known uterine fibroid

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
