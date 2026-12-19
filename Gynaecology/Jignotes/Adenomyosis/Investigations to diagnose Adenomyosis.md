---
status: pending
tags: []
subject: Gynaecology
topic: Adenomyosis
up: 113
---
### Investigations to Diagnose Adenomyosis

The diagnosis of Adenomyosis is often challenging as it shares symptoms (menorrhagia, dysmenorrhea) and clinical signs (enlarged uterus) with Uterine Leiomyoma and [[Endometrial Hyperplasia]]. Definitive diagnosis is histologic, but imaging modalities have high accuracy.

#### 1. Clinical Assessment
While not definitive, clinical findings guide further investigation:
*   **Bimanual Examination:** The [[Uterus]] is typically **uniformly enlarged** but usually does not exceed **14 weeks** size.
*   **Consistency:** Often tender and boggy, unlike the firm consistency of a Fibroid.
*   **Tenderness:** Examination during menstruation may reveal a tender uterus.

---

#### 2. Transvaginal Sonography (TVS)
This is the **Investigation of Choice (IOC)** and the initial screening modality due to availability and cost-effectiveness.

**Diagnostic Criteria on TVS:**,
*   **Myometrial Echotexture:** Heterogeneous myometrial echotexture (coarse appearance).
*   **Cysts:** Presence of myometrial cysts or **hypoechoic lacunae** (fluid-filled spaces representing focal adenomyosis or dilated glands).
*   **Uterine Enlargement:** Asymmetrical uterine enlargement (usually the posterior wall is thicker than the anterior wall).
*   **Borders:** Indistinct endometrial-myometrial border (poor definition of the Junctional Zone).
*   **Subendometrial Halo:** Thickening of the subendometrial halo.
*   **Linear Striations:** Fan-shaped shadowing or linear striations radiating from the endometrium into the myometrium.

> [!warning] Diagram Alert
> Transvaginal ultrasound showing a 'Globular Uterus' with asymmetric thickening of the posterior myometrial wall and small myometrial cysts

---

#### 3. Magnetic Resonance Imaging (MRI)
[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] is the **most accurate non-invasive test**. It is superior to ultrasound for mapping the extent of disease and differentiating adenomyosis from leiomyomas.

**Diagnostic Findings on T2-Weighted Images:**,
*   **Junctional Zone (JZ) Assessment:** This is the key diagnostic feature.
    *   **Normal:** JZ thickness < 8 mm.
    *   **Diagnostic for Adenomyosis:** JZ thickness **> 12 mm**.
    *   **Indeterminate:** JZ thickness 8–12 mm (requires secondary signs for diagnosis).
*   **Bright Foci:** Presence of high-signal intensity foci (bright spots) within the myometrium on T2-weighted images. These represent **heterotopic endometrial glands** and small hemorrhagic cysts.
*   **Signal Intensity:** Adjacent smooth muscle hyperplasia appears as areas of reduced signal intensity.

**Table: Comparison of Imaging Findings**

| Feature | Transvaginal Sonography (TVS) | Magnetic Resonance Imaging (MRI) |
| :--- | :--- | :--- |
| **Uterine Size** | Globular, asymmetric enlargement | Globular enlargement |
| **Myometrium** | Heterogeneous, "rain shower" appearance | Thickened Junctional Zone |
| **Cysts** | Hypoechoic lacunae | High signal intensity foci (T2) |
| **Margins** | Indistinct borders | Poorly defined margins |
| **Status** | **Investigation of Choice (IOC)** | **Most Accurate Non-invasive Test** |

---

#### 4. Hysteroscopy
*   **Role:** While primarily used for intrauterine pathology (polyps, submucous fibroids), it can provide clues for adenomyosis.
*   **Findings:**
    *   Irregular, hypervascular endometrium.
    *   Pitting or diverticula-like defects in the uterine wall.
    *   "Strawberry pattern" or hypervascularity.
    *   Endometrial biopsy can be taken to rule out other pathologies like Endometrial Carcinoma.

---

#### 5. Histopathology (HPE)
*   **Status:** **Gold Standard** for diagnosis.
*   **Procedure:** Usually obtained retrospectively after [[Hysterectomy]].
*   **Microscopic Criteria:**
    *   Presence of endometrial glands and stroma within the Myometrium.
    *   Usually found more than **2.5 mm** (or one low-power field) beneath the basal layer of the endometrium.
    *   Associated hypertrophy and hyperplasia of the surrounding myometrium.

**Note:** Myometrial needle biopsy is *not* routinely recommended due to high false-negative rates (blind procedure) and risk of bleeding.

---

#### 6. Serum Markers
*   **CA-125:** May be raised in women with adenomyosis, similar to [[Endometriosis]], but it is non-specific and not used for routine diagnosis.

---

### Mnemonic for USG Features of Adenomyosis: **"RAIN"**
*   **R** - **R**ain shower appearance (linear striations)
*   **A** - **A**symmetrical thickening (Posterior > Anterior)
*   **I** - **I**ndistinct junctional zone
*   **N** - **N**odules/Cysts (myometrial cysts)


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
