---
status: pending
tags: []
subject: Physiology
topic: Male Reproductive System
up: 1014
---

# Testosterone Transport and Metabolism

### Transport of Testosterone

Following its synthesis and secretion by the [[Leydig cells]] of the testes, [[testosterone]] enters the systemic circulation and the local testicular fluid. Its highly lipophilic nature requires it to be bound to transport proteins in an aqueous environment like blood.

*   **Protein-Bound Testosterone (~97%):**
    *   **Sex hormone-binding globulin (SHBG):** About 45-65% of circulating testosterone is tightly bound to this beta-globulin. SHBG serves as a circulating reservoir and limits the rapid clearance of the hormone.
    *   **Plasma [[Albumin]]:** About 30-50% is loosely bound to albumin. Because this binding is weak, albumin-bound testosterone easily dissociates and is readily available to tissues.
*   **Free Testosterone (~2-3%):** This is the biologically active fraction that can freely diffuse across target cell membranes to exert its physiological effects. 
*   **Local Testicular Transport:** Within the seminiferous tubules, testosterone binds to Androgen-binding protein (ABP). ABP is secreted by [[Sertoli cells]] under the influence of [[Follicle-stimulating hormone]] (FSH). This binding traps testosterone, maintaining an extremely high local concentration necessary for optimal [[spermatogenesis]].

### Peripheral Conversion (Metabolism in Target Tissues)

In many target tissues, testosterone acts as a prohormone and undergoes critical peripheral conversion to mediate specific physiological effects. 

1.  **Amplification to [[Dihydrotestosterone]] (DHT):**
    *   Converted by the intracellular enzyme 5Î±-reductase.
    *   DHT is the biologically active form in many tissues and has 2-3 times greater affinity for the Androgen receptor than testosterone itself.
    *   *Major sites of action:* [[Prostate gland]], external genitalia, and hair follicles. 
    *   *Note:* DHT circulates in the plasma at roughly 10% of the concentration of testosterone.
2.  **Diversification to Estradiol:**
    *   Converted by the enzyme Aromatase (CYP19).
    *   Takes place in tissues like adipose tissue, the brain, and the Liver.
    *   *Major roles:* Important for bone resorption prevention, epiphyseal closure, and providing negative feedback to the Hypothalamus and Anterior pituitary.

> [!warning] Diagram Alert
> Flowchart depicting the peripheral conversion of testosterone into dihydrotestosterone (DHT) via 5Î±-reductase and estradiol via aromatase, showing respective target tissues

### Hepatic Degradation and Excretion

Testosterone that does not become fixed to tissues is rapidly metabolized and excreted. 
*   **Degradation in the Liver:** Circulating testosterone is metabolized by hepatic enzymes into inactive 17-ketosteroids (such as androsterone and etiocholanolone).
*   **Conjugation:** These inactive metabolites are conjugated to [[glucuronic acid]] or sulfates to make them water-soluble.
*   **Excretion:** The conjugated products are either secreted into the bile (and subsequently the feces) or filtered by the kidneys and excreted in the urine. 

### Mechanism of Action at Target Cells

As a steroid hormone, testosterone utilizes an intracellular signaling mechanism to alter gene expression and drive protein synthesis.

1.  **Cellular Entry:** Free testosterone, being highly lipophilic, diffuses directly through the lipid bilayer of the target cell membrane.
2.  **Intracellular Conversion (Tissue Dependent):** In tissues like the prostate, testosterone is converted to Dihydrotestosterone by 5Î±-reductase. In muscle and bone, testosterone acts directly without conversion.
3.  **Receptor Binding:** Testosterone or DHT binds to a cytoplasmic/nuclear Androgen receptor.
4.  **Nuclear Translocation & Gene Transcription:** 
    *   The steroid-receptor complex undergoes a conformational change, dimerizes, and translocates into the nucleus.
    *   It binds to specific DNA sequences known as *androgen response elements*.
    *   This binding acts as a transcription factor, activating RNA polymerase and inducing **DNA-RNA transcription**.
5.  **Translation & Cellular Response:** The newly formed mRNA is translated into proteins that mediate the diverse androgenic (masculinizing) and anabolic (growth-promoting) effects, such as increased muscle mass and bone density.

> [!warning] Diagram Alert
> Diagram showing the intracellular mechanism of action of testosterone and DHT, including cellular entry, binding to the androgen receptor, nuclear translocation, and subsequent gene transcription

### Summary of Androgen Forms

| Hormone Form | Key Enzyme / Carrier | Primary Physiologic Role |
| :--- | :--- | :--- |
| **Free Testosterone** | None | Direct anabolic effects on skeletal muscle, bone growth, and voice deepening. |
| **Dihydrotestosterone (DHT)** | 5Î±-reductase | External genitalia differentiation, prostate growth, male-pattern hair growth/baldness. |
| **Estradiol** | Aromatase | Bone remodeling (epiphyseal closure), libido, and feedback inhibition of GnRH/LH. |
| **SHBG-Bound Testosterone** | Sex hormone-binding globulin | Systemic transport, preventing rapid degradation in the liver. |
| **ABP-Bound Testosterone** | Androgen-binding protein | Maintenance of high androgen concentration in the seminiferous tubules for spermatogenesis. |

> **Mnemonic for the Fate of Testosterone: The "ABCD" of Testosterone**
> *   **A**ctive form in tissues $\rightarrow$ DHT
> *   **B**ound in plasma $\rightarrow$ SHBG & Albumin
> *   **C**onverted $\rightarrow$ Estradiol (by aromatase)
> *   **D**egraded $\rightarrow$ Liver (into 17-ketosteroids)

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
