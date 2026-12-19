---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 82
---

# Glutamic acid

### Chemistry and Classification of Glutamic Acid

Glutamic acid (or glutamate) is an acidic amino acid classified chemically as a monoamino dicarboxylic acid. 
*   **Nutritional Classification:** It is a nonessential amino acid, meaning it can be synthesized by the human body and is not strictly required in the diet.
*   **Metabolic Classification:** It is a purely glucogenic amino acid, as its carbon skeleton can be converted into glucose.
*   **Polarity and Charge:** At physiological pH, it contains a negatively charged side chain and functions as a polar amino acid.

### Biosynthesis

Glutamic acid holds a central role in amino acid metabolism. It is primarily synthesized in the body via two mechanisms:
1.  **Reductive Amidation:** Alpha-ketoglutarate ($\alpha$-ketoglutarate), an intermediate of the [[Citric Acid Cycle|TCA cycle]], is converted to glutamate by the enzyme glutamate dehydrogenase (GDH), a reaction that incorporates free [[ammonia]].
2.  **Transamination:** Through [[transamination]] reactions, the $\alpha$-amino group of most amino acids is transferred to alpha-ketoglutarate to yield glutamate.

### Role in Nitrogen Metabolism (Transdeamination)

Glutamate is unique and acts as a "collection center" for the amino groups of other amino acids in the biological system. 
*   **Transamination:** The toxic $\alpha$-amino groups of various amino acids are transferred to alpha-ketoglutarate to form glutamate, catalyzed by aminotransferases. 
*   **Oxidative Deamination:** Glutamate is the only amino acid that undergoes rapid and significant oxidative deamination at a high rate in mammalian tissues. The enzyme glutamate dehydrogenase strips the amino group from glutamate, releasing free ammonia ($NH_3$) which is then channeled into the [[Urea Cycle|urea cycle]] for detoxification.
*   **Transdeamination:** The coupled physiological process of transamination followed by oxidative deamination of glutamate is collectively referred to as transdeamination.

### Metabolic Functions and Specialized Products

Glutamate is a highly versatile amino acid that serves as a precursor for several biologically critical compounds.

| Product Formed | Key Enzyme/Process | Biological Role |
| :--- | :--- | :--- |
| **[[Gamma-aminobutyric acid]] (GABA)** | Glutamate decarboxylase (requires pyridoxal phosphate) | Major inhibitory neurotransmitter in the brain; forms the GABA shunt in the TCA cycle. |
| **[[Glutamine]]** | Glutamine synthetase (requires ATP) | Storehouse and non-toxic transport form of ammonia in the blood (first line of trapping ammonia in the brain). |
| **[[Glutathione]]** | Sequential peptide bond formation | A tripeptide ($\gamma$-glutamyl-cysteinyl-glycine) crucial for free radical scavenging and maintaining RBC membrane integrity. |
| **N-Acetylglutamate (NAG)** | N-Acetylglutamate synthase | Positive allosteric activator of carbamoyl phosphate synthetase I (CPS-I), the rate-limiting enzyme of the urea cycle. |
| **Gamma-carboxyglutamate (Gla)** | Vitamin K-dependent carboxylase | Binds $Ca^{2+}$ in [[clotting factors]] (Factors II, VII, IX, and X) to facilitate blood coagulation. |

*Note: Glutamate also provides the carbon skeletons for the synthesis of other amino acids such as [[proline]] and [[arginine]], and it is an essential constituent of [[Folic Acid|folic acid]].*

**Mnemonic to remember products of Glutamate:**
**4 G's of Glutamate:**
*   **G**ABA
*   **G**lutamine
*   **G**lutathione
*   **G**amma-carboxyglutamate

> [!warning] Diagram Alert
> Flowchart demonstrating the central role of glutamate in nitrogen metabolism, showing transamination inputs from other amino acids, and outputs to urea, glutamine, GABA, and glutathione

### Role in the Nervous System

*   **Excitatory Neurotransmitter:** While its derivative GABA is inhibitory, glutamate itself is the major excitatory neurotransmitter in the brain and spinal cord. 
*   **Receptor Activation:** It mediates postsynaptic excitation by binding to specific synaptic receptors, such as the NMDA receptor, playing a critical role in memory formation, learning, and synaptic plasticity.
*   **Ion Transport:** Glutamic acid assists in the transport of $K^+$ ions in brain tissue.

### Catabolism

When glutamate is degraded, it is converted back to alpha-ketoglutarate (either by transamination or by glutamate dehydrogenase). The resulting alpha-ketoglutarate is an intermediate of the TCA cycle, where it can be completely oxidized to yield ATP, or channeled into [[gluconeogenesis]]. 

### Clinical Significance

*   **Vitamin B6 Deficiency:** The synthesis of GABA from glutamate requires pyridoxal phosphate (a Vitamin B6 derivative). In Vitamin B6 deficiency, GABA production falls, leading to neuronal hyperexcitability and convulsions (epileptic seizures), especially in infants.
*   **Ammonia Toxicity (Hepatic Encephalopathy):** In severe liver disease, accumulating ammonia drives the excessive conversion of glutamate to glutamine via glutamine synthetase. This depletes the brain's stores of glutamate and alpha-ketoglutarate, impairing the TCA cycle and ATP production, ultimately causing cerebral edema and coma. 
*   **Chinese Restaurant Syndrome:** Monosodium glutamate (MSG) is a widely used food flavoring agent. In some intolerant individuals, it provokes a brief, reversible flu-like reaction characterized by headaches, sweating, and weakness, known as Chinese restaurant syndrome.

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
