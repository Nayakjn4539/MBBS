---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 306
---

# Danazol

*Disclaimer: While the specific indications for hereditary angioedema and the crucial drug interaction with carbamazepine are derived directly from the provided sources, the remainder of this comprehensive pharmacological profile (mechanism of action, secondary uses, and adverse effects) is drawn from external medical knowledge to provide a complete, exam-ready note. Please independently verify the external information.*

#### Classification & Chemistry
*   Danazol is a synthetic steroid derivative of ethisterone.
*   It functions as a weak androgen and possesses anabolic and progestinic properties, while acting as an antagonist to [[estrogen]]s.

#### Mechanism of Action
*   **Suppression of Gonadotropins:** It inhibits the mid-cycle surge of [[follicle-stimulating hormone]] (FSH) and [[luteinizing hormone]] (LH) from the anterior pituitary. 
*   **Enzyme Inhibition:** It directly inhibits multiple steroidogenic enzymes in the [[ovaries]], depressing overall estrogen production.
*   **Protein Binding:** It binds to sex hormone-binding globulin (SHBG) and corticosteroid-binding globulin (CBG), displacing endogenous hormones.
*   **Net Physiological Effect:** Creates a high-androgen, low-estrogen environment that effectively induces atrophy of endometrial tissue.

> [!warning] Diagram Alert
> Flowchart illustrating Danazol's dual mechanism: top-down suppression of the hypothalamic-pituitary-ovarian axis (decreasing FSH/LH) and direct inhibition of ovarian steroidogenic enzymes leading to target tissue atrophy

#### Clinical Indications
1.  **Hereditary Angioneurotic Oedema (HAE):** Danazol is clinically effective and indicated for the prophylaxis and prevention of acute attacks in patients with hereditary angioneurotic oedema. It works by stimulating the hepatic synthesis of C1 esterase inhibitor.
2.  **[[Endometriosis]]:** Promotes the regression and atrophy of ectopic endometrial tissue (historically a primary treatment, though newer agents are often preferred now due to its side effect profile).
3.  **Fibrocystic Breast Disease:** Reduces breast nodularity and severe mastalgia (breast pain).

#### Pharmacokinetics & Important Drug Interactions
*   Danazol undergoes extensive hepatic metabolism and acts as a strong enzyme inhibitor.
*   **CRITICAL INTERACTION:** Danazol inhibits the metabolism of [[carbamazepine]]. Co-administration can lead to dangerously elevated plasma levels of the anticonvulsant, precipitating severe carbamazepine toxicity.

#### Adverse Effects
The adverse effect profile is largely driven by its androgenic and hypoestrogenic properties:
*   *Androgenic Effects:* [[Hirsutism]], acne, oily skin, [[Alopecia Areata|alopecia]], and deepening of the voice (which may be irreversible).
*   *Hypoestrogenic Effects:* Hot flushes, decreased breast size, atrophic vaginitis, and emotional lability.
*   *Metabolic Effects:* Weight gain, fluid retention (edema), and an altered [[Lipid Metabolism And Transport|lipid profile]] (decreased [[High Density Lipoprotein|high-density lipoprotein]] and increased [[Low-Density Lipoproteins|low-density lipoprotein]]).
*   *Hepatic Effects:* Mild to moderate [[Alcohol Toxicity|hepatotoxicity]] and elevated liver enzymes.

#### Mnemonic for Danazol Adverse Effects
**DANA**
*   **D** - **D**eep voice (androgenic virilization)
*   **A** - **A**cne & Alopecia
*   **N** - **N**egative lipid changes (↓ HDL, ↑ LDL)
*   **A** - **A**menorrhea & Androgenic weight gain

#### Pharmacological Summary Table

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Synthetic androgen / ethisterone derivative |
| **Endocrine Profile** | Weak androgen, anti-estrogen |
| **Primary Uses** | Hereditary Angioneurotic Oedema, Endometriosis, Fibrocystic Breast Disease |
| **Major Drug Interaction** | Inhibits carbamazepine metabolism, risking toxicity |
| **Contraindications** | Pregnancy (highly teratogenic), severe [[Chronic Liver Disease\|liver disease]], [[Cardiovascular Diseases\|cardiovascular disease]] |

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
