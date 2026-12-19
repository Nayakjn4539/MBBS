---
status: pending
tags: []
subject: Dermatology
topic: Hair Disorders
up: 210
---

# Hirsutism

Hirsutism is defined as the excessive growth of terminal hair in women, following an androgen-dependent pattern that is characteristically typical of male hair distribution. This condition is exclusively diagnosed in females. 

### Clinical Features
The altered growth pattern primarily affects the androgen-dependent areas of the body. 
*   **Affected Areas:** Upper lip, cheeks, chin, central chest, breasts, lower abdomen, and groin.
*   **Associated Findings:** Hirsutism may be the primary presenting complaint, but it is frequently associated with broader signs of hyperandrogenism and virilization.

> **Mnemonic for signs of Virilization:** **BAM! C-V**
> *   **B**alding (temporal balding)
> *   **A**cne / **A**menorrhea
> *   **M**asculine habitus
> *   **C**litoral hypertrophy
> *   **V**oice deepening

> [!warning] Diagram Alert
> Illustration showing the androgen-dependent areas of the face and body typically affected by hirsutism in females, highlighting the upper lip, chin, chest, and lower abdomen

### Etiology
Most cases of hirsutism are idiopathic, familial, or racially determined. Less commonly, it is triggered by an androgen-secreting tumor or a systemic endocrine disorder.

| Category | Specific Causes |
| :--- | :--- |
| **Racial & Familial** | Idiopathic causes, genetic predisposition |
| **Ovarian Hormonal** | [[Polycystic Ovarian Syndrome\|Polycystic ovary syndrome]] (PCOS), [[Arrhenoblastoma]], Menopause |
| **Adrenal Hormonal** | [[Cushing syndrome]], Virilizing tumors, Adrenogenital syndrome |
| **Pituitary Hormonal** | [[Acromegaly]], [[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]] |
| **Iatrogenic (Drugs)** | [[Anabolic steroids]], [[Progesterone]] |

### Diagnosis and Evaluation
The necessity of extensive laboratory testing in hirsutism is controversial. Testing is considered valuable only when it will actively alter patient management. 

*   **Clinical Assessment:** Mandatory hormonal testing is generally *not* required for patients with long-standing, stable hirsutism who lack overt signs of virilization. 
*   **Polycystic Ovary Syndrome (PCOS):** The diagnosis of PCOS can often be made clinically by identifying anovulation (defined as < 9 menstrual periods per year or periods > 40 days apart) alongside clinical signs of hyperandrogenism, such as hirsutism and acne.
*   **Congenital Adrenal Hyperplasia (CAH):** Adrenogenital syndrome (most often due to [[Congenital Adrenal Hyperplasia#21-Hydroxylase Deficiency|21-hydroxylase deficiency]]) can mimic PCOS. 
    *   It is best diagnosed via a corticotropin-stimulated 17-hydroxyprogesterone (17-HP) level greater than 10 ng/mL.
    *   A baseline 17-hydroxyprogesterone level less than 2 ng/mL has a good negative predictive value, while a level greater than 4 ng/mL offers a good positive predictive value.
    *   The diagnosis can be definitively confirmed through genotyping of the CYP21 gene.

### Treatment and Management
Treatment must be tailored to the underlying cause and the cosmetic desires of the patient.

*   **Physical Modalities:** Standard cosmetic removal of facial hair includes the use of chemical depilatories, waxing, and electrolysis. 
*   **Laser Therapy:** Laser hair removal is a highly effective modality. Options include the long-pulsed Nd:YAG laser, diode laser, and intense pulsed light depending on the patient's Fitzpatrick skin type.
*   **Medical Therapy:** Based on the etiology, systemic treatments may include [[antiandrogens]], [[oral contraceptives]] (e.g., combinations like ethinyl-estradiol with drospirenone), and [[Anti-Diabetic Drugs|metformin]] to manage insulin resistance commonly seen in patients with PCOS.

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
