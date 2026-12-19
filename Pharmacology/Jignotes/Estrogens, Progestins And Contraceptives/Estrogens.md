---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 296
---

# Estrogens

### Estrogens: Overview and Classification

Estrogens are a class of endogenously produced steroid hormones that are responsible for the development and maintenance of female secondary sexual characteristics. They play a critical physiological role in the neuroendocrine control of [[ovulation]], preparation of the reproductive tract for [[fertilization]] and [[implantation]], and regulation of various metabolic pathways. 

**Classification of Estrogens**
| Category | Examples |
| :--- | :--- |
| **Natural (Endogenous) Estrogens** | Estradiol (E2 - most potent, major ovarian estrogen), Estrone (E1 - primary postmenopausal estrogen), Estriol (E3 - primary pregnancy estrogen) |
| **Synthetic Steroidal Estrogens** | Ethinyl estradiol, Mestranol, Estradiol valerate, Estradiol cypionate |
| **Synthetic Non-steroidal Estrogens** | Diethylstilbestrol (DES) |

### Mechanism of Action

Estrogens exert their effects primarily by interacting with intracellular Nuclear receptors (Estrogen receptor alpha and Estrogen receptor beta). 

*   **Diffusion:** Being highly lipophilic, estrogens freely diffuse across the [[cell membrane]].
*   **Receptor Binding:** They bind to cytoplasmic or nuclear Estrogen receptors (ER).
*   **Gene Activation:** The hormone-receptor complex dimerizes and translocates to the nucleus, binding to specific DNA sequences known as the Estrogen-response element (ERE).
*   **Transcription:** The bound complex recruits coactivators or corepressors, subsequently altering gene transcription and leading to the synthesis of functional proteins.

> [!warning] Diagram Alert
> flowchart showing estrogen diffusing into the cell binding to its nuclear receptor translocating to the nucleus and altering gene transcription

### Pharmacological Actions

*   **Reproductive System:** Stimulates endometrial proliferation, sensitizes the myometrium to [[oxytocin]], and maintains the vaginal mucosal lining.
*   **Neuroendocrine System:** Exerts a strong negative feedback mechanism on the Hypothalamus and Anterior pituitary, leading to a decrease in the secretion of [[Follicle-stimulating hormone]] (FSH) and [[Luteinizing hormone]] (LH). 
*   **Bone Metabolism:** Maintains bone mineral density by inhibiting osteoclast activity and promoting osteoblast survival, preventing [[osteoporosis]].
*   **Lipid Metabolism:** Favorable lipid profile alterations by increasing High-density lipoprotein (HDL) and decreasing [[Low Density Lipoprotein|Low-density lipoprotein]] (LDL) and total [[cholesterol]].
*   **Coagulation:** Enhances blood coagulability by increasing circulating levels of specific clotting factors (Factors II, VII, IX, X) and decreasing Antithrombin III.

### Therapeutic Uses

1.  **Hormonal Contraception:** Highly effective when combined with [[progestins]] (e.g., combined oral contraceptive pills). They inhibit the midcycle [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]], thus preventing ovulation.
2.  **Menopause Hormone Therapy (MHT):** Used to relieve severe vasomotor symptoms (e.g., hot flashes) and vaginal atrophy in postmenopausal women. 
3.  **Primary Hypogonadism:** Used for estrogen replacement in conditions characterized by failure of ovarian development, such as [[Turner syndrome]].
4.  **Gender Transition Therapy:** Used in the management of transgender individuals seeking feminizing effects.

### Adverse Effects and Contraindications

**Adverse Effects**
*   Nausea and vomiting (most common early side effect).
*   Breast tenderness and mastalgia.
*   [[Edema]] and weight gain due to sodium and water retention.
*   Increased risk of thromboembolic events (e.g., [[Deep vein thrombosis]], [[Pulmonary Embolism   (Concept chapter Lung)|Pulmonary embolism]], and [[Stroke and Rheumatic Heart Disease\|stroke]]).
*   Increased risk of [[endometrial cancer]] (when estrogen is administered unopposed by a progestin in women with an intact uterus).
*   [[Cholelithiasis|Gallstones]] due to increased biliary cholesterol excretion.
*   Exacerbation of migraine headaches.

**Contraindications**
*   Estrogen-dependent neoplasms (e.g., undiagnosed [[breast cancer]] or endometrial cancer).
*   History of thromboembolic disease or severe [[Cardiovascular Diseases|cardiovascular disease]].
*   Undiagnosed abnormal genital bleeding.
*   Severe [[Chronic Liver Disease|liver disease]].

### Selective Estrogen Receptor Modulators (SERMs)

[[Selective Estrogen Receptor Modulators]] are compounds that act as estrogen agonists in certain tissues and antagonists in others.

| Drug | Agonist Activity | Antagonist Activity | Clinical Uses |
| :--- | :--- | :--- | :--- |
| **Tamoxifen** | Bone, Uterus, Liver | Breast | Treatment and prophylaxis of Breast cancer (ER-positive). *Note: Increases risk of endometrial cancer*. |
| **Raloxifene** | Bone, Liver | Breast, Uterus | Prevention and treatment of Postmenopausal osteoporosis. *Note: Does not increase risk of endometrial cancer*. |
| **Clomiphene** | Ovaries (mild) | Hypothalamus, Pituitary | Treatment of infertility/anovulation (e.g., in [[Polycystic Ovarian Syndrome\|Polycystic ovary syndrome]]). Blocks negative feedback, increasing FSH/LH to induce ovulation. |
| **Ospemifene** | Vaginal epithelium | Breast | Treatment of moderate to severe [[dyspareunia]] related to vulvar and vaginal atrophy. |

### Other Estrogen-Targeting Agents

*   **Fulvestrant:** A Selective Estrogen Receptor Downregulator (SERD). It is a pure estrogen receptor antagonist that binds to the receptor, destabilizes it, and promotes its degradation. Used for advanced, tamoxifen-resistant breast cancer.
*   **[[Aromatase Inhibitors]] (Anastrozole, Letrozole, Exemestane):** Block the enzyme aromatase, which converts androgens (like [[testosterone]] and [[androstenedione]]) into estrogens. Highly effective for estrogen-dependent breast cancer in postmenopausal women.

### Mnemonics

To remember the wide-ranging effects and adverse profiles of **ESTROGENS**:
*   **E** - **E**ndometrial proliferation (risk of cancer if unopposed)
*   **S** - **S**keletal maintenance (prevents osteoporosis)
*   **T** - **T**hromboembolism risk increased (DVT/PE)
*   **R** - **R**eceptors are intracellular/nuclear
*   **O** - **O**varian suppression (decreases FSH/LH)
*   **G** - **G**allstones (increases biliary cholesterol)
*   **E** - **E**dema (fluid retention)
*   **N** - **N**ausea and breast tenderness
*   **S** - **S**econdary sex characteristics maintenance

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
