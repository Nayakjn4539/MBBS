---
status: pending
tags: []
subject: Gynaecology
topic: Amenorrhea
up: 87
---

# Simmond disease

### Simmonds' Disease (Pituitary Cachexia)

**Simmonds' disease**, also known as **pituitary cachexia**, is a chronic deficiency of function of the anterior pituitary gland (panhypopituitarism). It results in the atrophy of the gonads, thyroid, and adrenal cortex. In the context of gynecology, it is a significant cause of **Compartment III** (Disorders of the Anterior Pituitary) [[secondary amenorrhea]].

#### Etiology and Pathogenesis
Simmonds' disease involves the complete or near-complete destruction of the anterior pituitary tissue. While the clinical picture is similar to [[Sheehan Syndrome|Sheehan's syndrome]], Simmonds' disease encompasses causes unrelated to postpartum hemorrhage.

*   **Destruction:** Typically requires destruction of >75-90% of the functioning pituitary gland tissue.
*   **Causes:**
    *   **Tumors:** [[Pituitary Gland#Craniopharyngioma|Craniopharyngioma]], chromophobe adenoma, or metastatic lesions.
    *   **Trauma:** Severe head injury affecting the pituitary stalk or gland.
    *   **Infections:** [[Tuberculosis]], [[syphilis]], or mycotic infections affecting the sella turcica.
    *   **Granulomatous diseases:** [[Sarcoidosis]], histiocytosis.
    *   **Vascular:** Non-obstetric vascular accidents or cavernous sinus thrombosis.

#### Clinical Features
The clinical presentation is characterized by the sequential or simultaneous loss of pituitary tropic hormones. The classic description includes **severe weight loss**, though modern medicine recognizes that cachexia is not always present.

**1. Gonadal Failure (Loss of FSH/LH):**
*   Secondary amenorrhea (often the presenting symptom in women).
*   Loss of libido.
*   Atrophy of the breasts and external genitalia.
*   Infertility.

**2. Adrenal Failure (Loss of ACTH):**
*   General weakness, asthenia, and fatigue.
*   **Hypoglycemia** and insulin sensitivity.
*   **Hypotension** and orthostatic dizziness.
*   Loss of axillary hair and pubic hair (due to loss of adrenal androgens).
*   *Note: Unlike [[adrenocortical hypofunction - Addison's disease|Addison's disease]], hyperpigmentation is **absent** because ACTH (which contains MSH-like sequences) is low, not high.*

**3. Thyroid Failure (Loss of TSH):**
*   Apathy, cold intolerance, dry skin, and constipation.
*   Bradycardia.

**4. Somatic Changes:**
*   **Pituitary Cachexia:** Extreme weight loss and emaciation (though some patients may remain normal weight).
*   **Premature Senility:** The patient appears much older than their actual age (progeria-like appearance).
*   Wrinkled, dry, pale skin (alabaster skin).
*   Loss of teeth and hair.

> [!warning] Diagram Alert
> Illustration comparing a healthy patient to a patient with Simmonds' disease, highlighting features like cachexia, loss of axillary/pubic hair, and premature aging skin.

#### Differential Diagnosis: Simmonds' Disease vs. Sheehan's Syndrome

While both result in panhypopituitarism, the etiology and specific features differ.

| Feature | Simmonds' Disease | Sheehan's Syndrome |
| :--- | :--- | :--- |
| **Primary Etiology** | Non-obstetric (Tumor, Trauma, Infection) | Obstetric: Severe [[postpartum hemorrhage]] leading to pituitary necrosis |
| **Onset** | Insidious, unrelated to pregnancy | Follows a complicated delivery |
| **Key Physical Feature** | **Severe Cachexia** (Classical) | Patient is usually **not** cachectic (may be obese or normal) |
| **Lactation** | N/A | **Failure of lactation** is the earliest sign |
| **Skin Appearance** | Prematurely aged, wrinkled | Waxy, pale, "alabaster" skin |

#### Diagnosis
*   **Hormonal Profile:**
    *   **Gonadotropins:** Low [[Follicle-Stimulating Hormone\|FSH]], [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]], and [[Cholesterol to steroid hormones\|estradiol]].
    *   **Thyroid:** Low T3, T4, and low or normal [[Thyroid-Stimulating Hormone|TSH]] (Central Hypothyroidism).
    *   **Adrenal:** Low [[cortisol]] and low [[Adrenocorticotropic Hormone|ACTH]].
    *   **Prolactin:** Low levels (unless caused by a prolactin-secreting tumor).
    *   **Growth Hormone:** Low [[Insulin-like Growth Factors|IGF-1]] and GH levels.
*   **Imaging:**
    *   **MRI of the Sella Turcica:** To visualize tumors, empty sella, or granulomatous infiltrates.
*   **Challenge Tests:**
    *   **Progesterone Challenge Test:** Negative (Withdrawal bleeding does not occur due to hypoestrogenism).
    *   **Estrogen + Progesterone Challenge Test:** Positive (Uterus is responsive, confirming the defect is not uterine).

#### Management
Treatment involves lifelong replacement of the deficient target organ hormones.

1.  **Corticosteroid Replacement:** **Must be started first** to prevent an adrenal crisis.
    *   [[Hydrocortisone]] or [[Prednisolone]].
2.  **Thyroid Hormone Replacement:**
    *   Levothyroxine (Start *after* corticosteroids to avoid precipitating adrenal crisis).
3.  **Sex Steroid Replacement (HRT):**
    *   Estrogen and Progesterone (e.g., [[Oral Contraceptive Pills]]) to restore secondary sexual characteristics, prevent [[osteoporosis]], and induce withdrawal bleeding (for psychological benefit).
4.  **Growth Hormone:**
    *   Recombinant [[Somatotropes|human growth hormone]] (if indicated and affordable for quality of life).
5.  **Treatment of Underlying Cause:**
    *   Surgery or radiotherapy if a tumor (e.g., craniopharyngioma) is the cause.
    *   Anti-tubercular therapy (ATT) if genital tuberculosis/systemic TB is the cause.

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
