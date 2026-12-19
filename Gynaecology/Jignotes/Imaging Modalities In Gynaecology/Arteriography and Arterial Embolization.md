---
status: pending
tags: []
subject: Gynaecology
topic: Imaging Modalities In Gynaecology
up: 326
---

# Arteriography and Arterial Embolization

### Arteriography and Arterial Embolization in Gynecology

Arteriography and arterial embolization are interventional radiological procedures that have revolutionized the management of various obstetric and gynecological conditions, particularly those involving hemorrhage or vascular tumors.

### 1. General Principles

**Arteriography (Angiography):**
*   **Definition:** A diagnostic imaging technique used to visualize the lumen of blood vessels and organs of the body, particularly the arteries, veins, and the heart chambers.
*   **Method:** Radio-opaque contrast agents are injected into the blood vessel and imaged using X-ray based techniques such as fluoroscopy.
*   **Role:** It maps the vascular anatomy and identifies the source of bleeding or the blood supply to a tumor prior to embolization.

**Arterial Embolization:**
*   **Definition:** A minimally invasive therapeutic procedure that involves the deliberate occlusion of a blood vessel to stop bleeding or devascularize a tumor.
*   **Mechanism:** Introduction of embolic agents leads to devascularization $\rightarrow$ ischemia $\rightarrow$ necrosis of the target tissue.

---

### 2. Uterine Artery Embolization (UAE) for Leiomyomas

[[Uterine artery embolization]] is a widely accepted alternative to surgery ([[hysterectomy]] or [[Myomectomy#Myomectomy|myomectomy]]) for the treatment of symptomatic uterine fibroids.

#### **Technique**
*   **Access:** Percutaneous cannulation of the femoral artery is performed by an interventional radiologist.
*   **Catheterization:** Both uterine arteries are super-selectively cannulated, usually through a single femoral puncture.
*   **Guidance:** The procedure is performed under fluoroscopic guidance.
*   **Embolic Agents:** Particles are injected until blood flow is occluded or significantly slowed. Common agents include:
    *   Polyvinyl alcohol (PVA) particles.
    *   Gelatin sponges.
    *   Tris-acryl gelatin microspheres.
*   **Radiation Exposure:** The total radiation exposure (approx. 15 cGy) is comparable to one or two computed tomography (CT) scans or barium enemas.

> [!warning] Diagram Alert
> Schematic drawing showing a catheter entering the femoral artery, travelling up the aorta, and curving down into the internal iliac and uterine arteries to release embolic particles into a fibroid

#### **Indications**
*   Symptomatic leiomyomas causing:
    *   Menorrhagia (Heavy menstrual bleeding).
    *   Pain or pressure symptoms (bulk symptoms).
*   Patients who wish to retain their uterus but avoid major surgery.
*   Women with medical contraindications to surgery.

#### **Contraindications**
| Absolute | Relative |
| :--- | :--- |
| **Pregnancy** | Desire for future fertility (Effect on ovarian reserve and pregnancy outcomes is unclear), |
| Active pelvic infection | Large subserosal fibroids (pedunculated) - risk of detachment |
| Suspected malignancy (e.g., uterine sarcoma) | Coagulopathy |
| Severe allergy to contrast media | |

#### **Outcomes**
*   **Symptom Relief:** Significant reduction in bleeding and pain.
*   **Size Reduction:** Fibroids do not disappear but shrink in size.
*   **Recovery:** Rapid recovery with return to normal activity often within one day.

#### **Side Effects and Complications**
**1. Postembolization Syndrome:**
*   Occurs frequently after the procedure.
*   **Features:**
    *   Nausea and vomiting.
    *   Fever and malaise.
    *   Abdominal pain/cramping.
    *   [[Leukocytosis]].
*   **Management:** Usually self-limiting; managed with analgesics and antiemetics.

**2. Other Complications:**
*   **Passage of necrotic tissue:** Necrotic fibroid tissue may be expelled through the vagina.
*   **Infection:** Pyometra or sepsis may occur due to necrotic tissue.
*   **Ovarian Failure:** Occurs in 1–5% of cases due to inadvertent embolization of the ovarian blood supply (utero-ovarian anastomosis).
*   **Pain:** Ischemia causes significant pain requiring narcotic analgesia immediately post-procedure.

---

### 3. Embolization in Obstetric Hemorrhage

Angiographic embolization is a crucial tool in the management of intractable postpartum hemorrhage (PPH) and abnormal placentation.

*   **Primary PPH:** Used when medical management (uterotonics) and conservative surgical methods fail, often preventing hysterectomy.
*   **Secondary PPH:** Often the first-line treatment after infection is ruled out/treated.
*   **Placenta Accreta Spectrum:**
    *   Can be used prophylactically or therapeutically.
    *   **Conservative Management:** In cases of placenta accreta where the uterus is conserved, embolization of uterine arteries can minimize bleeding while the placenta autolyzes.
    *   **Pre-operative:** Balloon catheters may be placed in the internal iliac arteries prior to surgery to reduce blood loss during cesarean hysterectomy, although this is controversial.

---

### 4. Other Gynecological Applications

**Gestational Trophoblastic Neoplasia (GTN):**
*   **Hepatic Metastasis:** Hepatic artery embolization may be used to control bleeding from liver metastases in high-risk [[choriocarcinoma]].
*   **Vaginal Metastasis:** Embolization can control profuse bleeding from vaginal deposits.

**Pelvic Malignancies:**
*   Palliative measure to control severe bleeding from advanced [[Carcinoma of Cervix|cervical cancer]] or [[vaginal cancer]] when local measures fail.

**Postoperative Hemorrhage:**
*   Used to manage bleeding after gynecological surgeries (e.g., hysterectomy) where re-exploration is high risk or the bleeding source is difficult to localize surgically.

---

### Summary of Agents and Anatomy

**Anatomy Targeted:**
*   **Target Vessel:** Uterine Artery (Branch of Anterior Division of Internal Iliac Artery).
*   **Collateral Circulation:** Embolization is effective because the uterus has rich collateral circulation; the fibroids (which have end-artery supply) undergo necrosis, while the normal myometrium survives.

**Embolic Agents:**
*   **Temporary:** Gelatin sponge (Gelfoam) – allows recanalization later (often used in PPH).
*   **Permanent:** Polyvinyl alcohol (PVA) particles, Tris-acryl gelatin microspheres – used for fibroids.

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
