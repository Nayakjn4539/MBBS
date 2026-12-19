---
status: pending
tags: []
subject: Gynaecology
topic: Anatomy Of Female Genital Tract
up: 10
---

# Rectum and Anal Canal

### **Rectum and Anal Canal in Gynecology**

The rectum and anal canal act as the posterior relation to the female reproductive tract. Understanding this anatomy is critical for managing pelvic organ prolapse, [[perineal tears]] during childbirth, and rectovaginal fistulas.

---

#### **Anatomical Relations to the Vagina**

The posterior wall of the [[vagina]] (which is approximately 9 cm long) is closely related to the rectum and anal canal. These relations are divided into thirds:

*   **Upper Third:** Related to the Pouch of Douglas (Rectouterine pouch). This pouch separates the upper vagina and cervix from the rectum.
*   **Middle Third:** Related to the Ampulla of Rectum. The vagina and rectum are separated here by the rectovaginal septum (fascia of Denonvilliers).
*   **Lower Third:** Related to the Perineal Body. This fibromuscular structure separates the lower vagina from the anal canal.

> **Mnemonic for Posterior Relations of Vagina (Superior to Inferior):**
> **PAP**
> *   **P** = **P**ouch of Douglas
> *   **A** = **A**mpulla of Rectum
> *   **P** = **P**erineal Body

> [!warning] Diagram Alert
> Sagittal section of the female pelvis showing the relations of the uterus, vagina, bladder, and rectum

---

#### **Anal Sphincter Complex**

The anal canal is surrounded by a complex muscular apparatus essential for fecal continence.

**1. Internal Anal Sphincter (IAS)**
*   **Structure:** A thickened continuation of the circular smooth muscle of the rectum.
*   **Control:** Involuntary (Autonomic control).
*   **Function:** Responsible for 85% of resting anal tone. It contributes to passive continence.
*   **Appearance on Ultrasound:** Appears as a continuous hypoechoic band of smooth muscle.

**2. External Anal Sphincter (EAS)**
*   **Structure:** Striated skeletal muscle surrounding the IAS.
*   **Control:** Voluntary (Somatic control).
*   **Parts:** Subcutaneous, superficial, and deep.
*   **Innervation:** Supplied bilaterally by the pudendal nerve (S2–S4).
*   **Function:** Provides squeeze pressure for voluntary deferral of defecation.
*   **Appearance on Ultrasound:** Appears as a thick echogenic layer surrounding the IAS.

**3. Puborectalis Muscle**
*   **Structure:** Part of the levator ani muscle group.
*   **Function:** Forms a sling behind the rectum, creating the **anorectal angle** (kinking the rectum anteriorly) to maintain continence.

> [!warning] Diagram Alert
> Coronal view of the anal canal showing the Internal Sphincter, External Sphincter layers, and Levator Ani attachments

---

#### **Neurovascular Supply**

The blood supply and innervation are crucial for surgical dissection and understanding pain pathways.

##### **Arterial Supply**
| Artery | Origin | Area Supplied |
| :--- | :--- | :--- |
| **Superior Rectal Artery** | Branch of Inferior Mesenteric Artery | Upper Rectum |
| **Middle Rectal Artery** | Branch of Internal Iliac Artery | Middle/Lower Rectum |
| **Inferior Rectal Artery** | Branch of Internal Pudendal Artery | Anal Canal and Perineum |

##### **Venous Drainage**
*   Forms a submucosal plexus (hemorrhoidal plexus).
*   **Superior Rectal Vein** $\rightarrow$ Inferior Mesenteric Vein $\rightarrow$ Portal System.
*   **Middle/Inferior Rectal Veins** $\rightarrow$ Internal Iliac/Pudendal Veins $\rightarrow$ Systemic System.
*   *Clinical Significance:* This is a site of **portocaval anastomosis**. Increased intra-abdominal pressure (pregnancy, tumors) can cause dilation (hemorrhoids).

##### **Nerve Supply**
The innervation is divided by the **pectinate line (dentate line)**.

*   **Internal Anal Sphincter:**
    *   Sympathetic: L5 (via hypogastric plexus).
    *   Parasympathetic: S2–S4 (via pelvic plexus) causing relaxation.
*   **External Anal Sphincter:**
    *   Somatic: Pudendal Nerve (S2–S4).
*   **Sensory Innervation:**
    *   Rich sensory supply travels along the **inferior rectal branch** of the pudendal nerve. This allows discrimination between gas, liquid, and solid stool.

---

#### **Clinical Importance in Obstetrics and Gynecology**

**1. Rectal and Rectovaginal Examination**
*   **Purpose:** To palpate the uterosacral ligaments, rectovaginal septum, and Pouch of Douglas.
*   **Indications:**
    *   Staging of [[Hysterectomy|Cervical Cancer]] (to check parametrial involvement).
    *   Diagnosis of [[Endometriosis]] (nodularity in the cul-de-sac).
    *   Assessment of Rectocele vs. Enterocele.
    *   Evaluation of Ovarian Malignancy (metastasis to Pouch of Douglas).

**2. Perineal Tears (Obstetric Anal Sphincter Injuries - OASIS)**
*   **Third-Degree Tear:** Involves the anal sphincter complex (EAS and/or IAS) but the rectal mucosa is intact.
*   **Fourth-Degree Tear:** Involves the anal sphincter complex **and** the anal epithelium (rectal mucosa).
*   **Repair:** Requires identification of the glistening white fibrous capsule of the internal sphincter and the reddish skeletal muscle of the external sphincter. End-to-end or overlap repair techniques are used.

**3. Rectovaginal Fistula (RVF)**
*   An abnormal communication between the rectum and vagina.
*   **Etiology:** Obstetric trauma (unrepaired or broken down 4th-degree tear), Crohn's disease, malignancy, or radiation.
*   **Diagnosis:** Passage of flatus/stool per vagina. Confirmed by examining the rectovaginal septum.

**4. Pelvic Organ Prolapse**
*   **Rectocele:** Herniation of the rectum into the posterior vaginal wall due to a defect in the rectovaginal septum.
*   **Enterocele:** Herniation of the Pouch of Douglas (containing small bowel) into the upper vagina.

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
