---
status: pending
tags: []
subject: Surgery
topic: Head And Neck
up: 107
---

# Thyroglossal Duct Cysts and their Surgical Management

# Thyroglossal Duct Cyst (TGDC)

### Introduction and Embryology
The [[thyroglossal duct cyst]] is the most common congenital anomaly of the neck, resulting from the persistence of the embryological thyroglossal tract.

*   **Development:** The [[thyroid gland]] originates from the foramen caecum at the base of the tongue and descends in the midline of the neck to its final pretracheal position.
*   **Pathophysiology:** During this migration, the thyroid remains connected to the tongue by the thyroglossal duct. This duct normally involutes and disappears. If parts of this duct persist, secretory epithelium can give rise to a cyst.
*   **Location:** The cyst can occur anywhere along the course of the tract:
    *   **Subhyoid:** Most common location.
    *   Suprahyoid.
    *   Level of the thyroid cartilage.
    *   Floor of the mouth (sublingual).
    *   Inside the thyroid gland (rare).

> [!warning] Diagram Alert
> sagittal view of the head and neck showing the track of the thyroglossal duct from the foramen caecum, passing through/behind the hyoid bone, to the thyroid gland isthmus

### Clinical Features
TGDC is often seen in children but can present in adults (young adults/2nd or 3rd decade).

**History:**
*   **Swelling:** Usually a painless cystic swelling in the midline of the neck.
*   **History of Infection:** It may present as an abscess if infected.
*   **Fistula:** A thyroglossal fistula is never congenital; it is almost always acquired secondary to the rupture of an infected cyst or following incomplete surgical removal (incision and drainage).

**Physical Examination:**
*   **Site:** Midline of the neck (occasionally slightly to the left), usually just below the hyoid bone.
*   **Consistency:** Smooth, soft, and fluctuant (cystic). If under tension, it may feel firm.
*   **Transillumination:** Often transilluminant (though some sources note it may not be if contents are thick).
*   **Relations:** Nontender (unless infected) and mobile.
*   **Pathognomonic Signs:**
    1.  **Moves with Deglutition (Swallowing):** Because the cyst is attached to the hyoid bone/larynx via the tract.
    2.  **Moves with Protrusion of the Tongue:** This is the diagnostic sign. The cyst is connected to the foramen caecum at the base of the tongue. When the patient protrudes the tongue, the cyst moves upward.

**Tugging Sensation Test:**
The examiner holds the cyst between the thumb and forefinger while the patient opens their mouth (to relax the jaw). When the patient is asked to protrude the tongue, a distinct "tugging sensation" is felt by the examiner.

### Differential Diagnosis
| Condition | Differentiating Feature |
| :--- | :--- |
| Subhyoid bursitis | Difficult to distinguish clinically; moves with swallowing but *not* with tongue protrusion. |
| [[Dermoid cyst]] | Usually submental; does not move with swallowing or tongue protrusion. |
| Ectopic thyroid | Solid consistency; radioisotope scan confirms thyroid tissue. |
| Sebaceous cyst | Punctum present; skin adherent to the swelling. |
| [[Lymphadenitis]] | Multiple, tender, lateral location usually; history of infection. |
| [[Lipoma]] | Soft, lobulated, slip sign positive, does not move with swallowing. |

### Complications
1.  **Infection:** Can lead to abscess formation.
2.  **Fistula formation:** Spontaneous rupture or iatrogenic (after incision of an abscess) leads to a discharging sinus/fistula.
3.  **Malignancy:** Rare (<1%). Usually [[Papillary carcinoma of thyroid]] arising within the cyst wall. Suspect if the cyst becomes hard, fixed, or irregular, or if there is palpable lymphadenopathy.

### Investigations
1.  **Ultrasound Neck (USG):**
    *   Confirms the cystic nature.
    *   **Crucial:** Confirms the presence of a normal thyroid gland in its anatomical position. Removing a TGDC that contains the patient's *only* functioning thyroid tissue (ectopic thyroid) renders the patient permanently hypothyroid.
2.  **FNAC (Fine Needle Aspiration Cytology):**
    *   Shows cholesterol crystals and colloid.
    *   Helps rule out malignancy (Papillary carcinoma).
3.  **Thyroid Function Tests (TFT):** Generally euthyroid.
4.  **Thyroid Scan (Radioisotope):** Indicated if USG fails to locate a normal thyroid gland, to rule out ectopic thyroid.

### Surgical Management: Sistrunk's Operation
The definitive treatment for a thyroglossal cyst is surgical excision. Simple excision of the cyst alone is associated with a very high recurrence rate (up to 25%) and is **contraindicated**.

**Principle:**
The embryological tract passes close to or through the hyoid bone. Therefore, the cyst, the tract, and the central body of the hyoid bone must be removed en bloc.

**Procedure Steps (Sistrunk's Operation):**
1.  **Anesthesia:** General Anesthesia.
2.  **Incision:** A transverse curvilinear skin crease incision is made over the cyst (or an elliptical incision around a fistula opening).
3.  **Dissection:** Skin flaps (subplatysmal) are raised. The cyst is dissected free from surrounding tissues up to the hyoid bone.
4.  **Hyoid Resection:** The central part of the hyoid bone (approximately 1 cm) is excised using bone cutters. This is the most critical step to prevent recurrence.
5.  **Core-out Tract:** A core of tissue (muscle and tract) is dissected upwards from the hyoid bone toward the foramen caecum at the base of the tongue.
    *   *Technique:* The anaesthetist or assistant may place a finger in the mouth to push the base of the tongue downwards/forward to facilitate dissection and confirm the depth.
6.  **Ligation:** The tract is ligated and divided at the level of the foramen caecum.
7.  **Closure:** Muscles (geniohyoid/mylohyoid) are approximated. The wound is closed in layers. A drain may be placed.

> [!warning] Diagram Alert
> flowchart of Sistrunk's operation showing the removal of the cyst, the central body of the hyoid bone, and the suprahyoid tract up to the base of the tongue

**Outcome:**
*   Recurrence rate with simple excision: **~25%**.
*   Recurrence rate with Sistrunk's operation: **<5%**.

**Mnemonic for Sistrunk's:** **S**istrunk **S**trips **S**keletal **S**egment (Removes Hyoid Bone).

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
