---
status: pending
tags: []
subject: Biochemistry
topic: Plasma Proteins
up: 609
---
# Electrophoresis

## Definition and Core Principle
Electrophoresis is a specialized biochemical separation technique defined as the migration of charged particles (ions or macromolecules) through an electrolyte medium when subjected to an electrical field. The fundamental principle hinges on the electrical charge of the particles:
- **Cations** (positively charged molecules) migrate toward the **cathode** (negative electrode).
- **Anions** (negatively charged molecules) migrate toward the **anode** (positive electrode).
At a specific pH called the isoelectric point (pI), amphoteric molecules like proteins carry a net charge of zero (zwitterions) and will _not_ migrate in an electrical field. In clinical laboratories, electrophoresis of serum proteins is typically performed in an alkaline buffer (pH 8.6), rendering most proteins negatively charged so they migrate towards the anode.

### Principles of Protein Electrophoresis

Electrophoresis is an analytical technique extensively used for the separation of plasma proteins based on their net electrical charge and size. 
*   **Buffer and pH:** The procedure is typically performed using an agarose gel or cellulose acetate membrane with a veronal (barbitone) buffer at an alkaline pH of 8.6.
*   **Migration Pattern:** At pH 8.6, which is higher than the isoelectric points (pI) of major plasma proteins, all proteins take on a net negative charge and migrate toward the anode (positive electrode). 
*   **Separation Basis:** [[Albumin]] possesses the maximum net negative charge and moves the fastest toward the anode. Conversely, gamma globulins have the smallest net negative charge and migrate the least distance, staying closest to the cathode.
*   **Visualization:** After migration, the separated proteins are fixed and stained with dyes such as Amido Schwartz, Ponceau S, bromophenol blue, or Coomassie Blue, and the intensity of the bands is quantitated using a densitometer.
## Mathematical Basis of Migration
The velocity of a migrating molecule depends on its electrophoretic mobility ($\mu$) and the applied electrical field ($E$). This relationship is defined as:

$$ v = \mu \times E $$

The electrophoretic mobility ($\mu$) is determined by the net charge of the molecule and the frictional resistance it encounters:

$$ \mu = \frac{Z}{f} $$

_(Where $Z$ is the net charge on the molecule and $f$ is the frictional coefficient, which relies on the size and shape of the molecule)_.

## Factors Affecting Electrophoresis
The rate and efficiency of particle separation during electrophoresis depend on multiple variables:
1. **Net Charge:** Dictated by the pI of the molecule and the pH of the surrounding buffer.
2. **Mass, Size, and Shape:** Larger or irregularly shaped molecules encounter more frictional resistance and migrate slower.
3. **pH of the Medium:** Alters the ionization state of the molecules.
4. **Strength of the Electrical Field:** Higher voltage increases migration speed but also generates heat.
5. **Properties of the Supporting Medium:** Porosity and sieving effects of the gel.
6. **Temperature:** Affects buffer viscosity and can lead to protein denaturation if excessive heat is generated.

> [!Warning] Diagram alert: 
> ![schematic of gel electrophoresis apparatus with power supply, buffer tanks, gel matrix, and migrating sample bands](https://ars.els-cdn.com/content/image/3-s2.0-B9780444636881000070-f07-01-9780444636881.jpg)

## Types of Electrophoretic Techniques and Supporting Media

| Electrophoresis Type              | Supporting Media              | Primary Principle of Separation             | Example Variable |
| --------------------------------- | ----------------------------- | ------------------------------------------- | ---------------- |
| **Agar/Agarose Gel**              | Agarose polysaccharide        | Charge-to-mass ratio                        | $\vert Z \vert$  |
| **Cellulose Acetate**             | Cellulose acetate strip       | Charge-to-mass ratio                        | $\vert Z \vert$  |
| **Polyacrylamide Gel (PAGE)**     | Cross-linked acrylamide       | Charge and molecular size (sieving)         | $\vert Z \vert$  |
| **SDS-PAGE**                      | SDS + Polyacrylamide          | Molecular weight / Size only                | Mass             |
| **Isoelectric Focusing (IEF)**    | Media with pH gradient        | Isoelectric pH (pI-isoelectric point)       | pI               |
| **Two-Dimensional (2D)**          | IEF + SDS-PAGE                | 1st: pI<br>2nd: Molecular weight            | pI, Mass         |
| **Pulsed Field Gel (PFGE)**       | Agarose (alternating current) | Size (For huge DNA fragments)               | Mass             |
| **[[Capillary Electrophoresis]]** | Fused silica capillary tube   | Charge-to-mass ratio & Electro-osmotic flow | $\vert Z \vert$  |

### Specialized Methodologies
- **SDS-PAGE:** Proteins are boiled with the anionic detergent Sodium Dodecyl Sulfate (SDS). SDS binds to proteins (approximately one SDS molecule per two amino acids), imparting a massive uniform negative charge that overwhelms the protein's intrinsic charge. Proteins unfold into rod-like shapes and separate _exclusively_ based on molecular weight.
- **Pulsed Field Gel Electrophoresis (PFGE):** Used in epidemiological investigations of pathogenic organisms. The direction of the electrical current is altered at regular intervals, allowing massive DNA fragments ($>50$ kb to 400 kb) to snake through the agarose pores.
- **Two-Dimensional (2D) Electrophoresis:** Unsurpassed resolution for complex mixtures. Proteins are first separated in a tubular gel based on their pI (Isoelectric Focusing). The tube is then laid horizontally across an SDS-PAGE slab, and proteins are separated vertically by molecular weight.
- **Capillary Electrophoresis:** Utilizes a tiny silica capillary (50-100 microns wide), requiring only nanoliter sample volumes and very high voltages (up to 25,000 volts). This results in extremely rapid and highly efficient separations within minutes.

## Clinical Applications in Laboratory Medicine
### 1. Serum Protein Electrophoresis (SPEP)
Routine separation of plasma/serum proteins on cellulose acetate or agarose gel at pH 8.6 yields five distinct bands.

**Normal Distribution:**
Normal human serum separates into five distinct functional bands. Serum is preferred over plasma for this test. If plasma is used, [[fibrinogen]] forms a prominent distinct band between the beta and gamma regions, which can easily be misdiagnosed as an abnormal paraprotein (M-band).

| Protein Fraction     | Relative Concentration (%) | Key Protein Components                                                                                                    |
| :------------------- | :------------------------- | :------------------------------------------------------------------------------------------------------------------------ |
| **Pre Albumin**      | $< 1\%$                    | Transthyretin, Retinol Binding Protein                                                                                    |
| **Albumin**          | 55–65%                     | [[Albumin\|Serum albumin]] (Most prominent and fastest-moving band).                                                      |
| **Alpha-1 globulin** | 2–4%                       | [[Alpha 1 antitrypsin]] (makes up most of this band), Alpha-acid Glycoprotein, Alpha Lipoprotein                          |
| **Alpha-2 globulin** | 6–12%                      | [[Alpha-2 macroglobulin]], Haptoglobin, [[Ceruloplasmin]].                                                                |
| **Beta globulin**    | 8–12%                      | [[Low-density lipoproteins]] (LDL), [[Iron\|Transferrin]], [[C-Reactive Protein#C-Reactive Protein\|C-reactive protein]]. |
| **Gamma globulin**   | 12–22%                     | [[Immunoglobulins]] (IgG, IgA, IgM, IgD, IgE).                                                                            |

> [!warning] Diagram Alert
> ![Schematic representation of normal serum protein electrophoresis on agarose gel, showing the 5 distinct peaks generated by a densitometer scanning from the anode to the cathode](https://d45jl3w9libvn.cloudfront.net/jaypee/static/books/9789350904299/Chapters/images/98-2.jpg)

**Pathological SPEP Patterns:**
- _Multiple Myeloma (Plasma Cell Dyscrasia):_ Characterized by a sharp, dense, tall spike (M-band or monoclonal spike) localized in the $\gamma$ or $\beta$ region.
- _Nephrotic Syndrome:_ Albumin is severely decreased (lost in urine). Smaller globulins ($\alpha_1$, $\beta$, $\gamma$) are also decreased, while the massive $\alpha_2$-macroglobulin is retained, creating a prominent $\alpha_2$ spike.
- _Hepatic Cirrhosis:_ Albumin synthesis is drastically reduced. A broad, polyclonal increase in immunoglobulins occurs, causing the $\beta$ and $\gamma$ bands to fuse, a pathognomonic finding known as _$\beta$-$\gamma$ bridging_.
- _Acute Inflammation:_ Slight drop in albumin accompanied by an elevated $\alpha_2$ band (due to acute-phase reactants like haptoglobin).

### 2. Hemoglobin Electrophoresis
Crucial for diagnosing hemoglobinopathies (like Sickle Cell Anemia) and Thalassemias.
- **Sickle Cell Disease (HbS):** The glutamate residue (negatively charged) at position 6 of the $\beta$-globin chain is mutated to a valine residue (neutral nonpolar). Because HbS lacks this negative charge, it migrates _slower_ toward the anode compared to normal adult hemoglobin (HbA).
- **Hemoglobin C Disease (HbC):** Glutamate is replaced by lysine (positively charged). HbC migrates even slower than HbS.

### 3. Isoenzyme Separation
Separation identifies specific tissue damage based on the predominant isoenzyme fraction elevated in plasma.
- _Lactate Dehydrogenase (LDH):_ Separates into 5 tetrameric isoenzymes. $LDH_1$ (H4) moves fastest to the anode and is elevated in myocardial infarction. $LDH_5$ (M4) moves slowest and is elevated in hepatic and skeletal muscle injury.
- _Creatine Kinase (CK):_ Separates into 3 dimeric isoenzymes. $CK_1$ (BB) moves fastest, $CK_2$ (MB) is intermediate (cardiac marker), and $CK_3$ (MM) is the slowest.

### 4. Nucleic Acid Analysis (DNA and RNA)
Nucleic acids possess a uniform negative charge due to their phosphate backbones. In agarose or polyacrylamide gels, DNA and RNA separate strictly based on their fragment length (molecular size).
- Used universally post-PCR to isolate amplified target genes.
- Essential first step in _Southern blotting_ (DNA), _Northern blotting_ (RNA), and Sanger sequencing methodologies.

---
**Medical Mnemonic** To remember the sequence of serum protein migration on an SPEP gel from the fastest (Anode) to the slowest (Cathode): _“**Al**most **A**ll **A**ctive **B**oys **G**roan”_ **Al**bumin $\rightarrow$ **A**lpha-1 $\rightarrow$ **A**lpha-2 $\rightarrow$ **B**eta $\rightarrow$ **G**amma

### Abnormal Electrophoretic Patterns in Disease
Alterations in the standard 5-band pattern provide immense diagnostic value for various clinical conditions.

#### 1. [[Multiple Myeloma]] (Monoclonal Gammopathy)
*   **Pattern Change:** A sharp, narrow, spike-like band called the **M-band** (or myeloma band/paraprotein) appears. 
*   **Pathology:** Results from the malignant, monoclonal proliferation of a single clone of plasma cells producing identical immunoglobulins (usually IgG or IgA). 
*   **Location:** The M-band is typically localized in the gamma globulin region, often accompanied by a slight decrease in the albumin band. 

#### 2. Hepatic Cirrhosis
*   **Pattern Change:** Decreased albumin peak with a broad, polyclonal increase in the gamma globulin fraction. 
*   **Hallmark Sign:** **Beta-gamma bridging** (fusion of the beta and gamma bands). 
*   **Pathology:** The liver's capacity to synthesize albumin is impaired, leading to a thin albumin band. In compensation to maintain oncotic pressure, the reticuloendothelial system increases globulin production. The bridging effect specifically arises due to elevated levels of [[IgA]], which migrates in the slow beta and fast gamma regions, filling the gap between them.

#### 3. [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]
*   **Pattern Change:** Severe decrease in albumin alongside a sharp and highly prominent **alpha-2 globulin** band.
*   **Pathology:** Damaged glomerular basement membranes allow the massive urinary loss of lower-molecular-weight proteins, predominantly albumin and gamma globulins. High-molecular-weight proteins that cannot pass through the kidneys, such as alpha-2 macroglobulin and beta-lipoproteins, are retained in the blood. The liver also upregulates their synthesis, resulting in a dramatically elevated alpha-2 globulin spike.

#### 4. [[Acute Inflammation]] and Infection
*   **Pattern Change:** Smooth, broad-based elevation of the **alpha-1 globulin** and **alpha-2 globulin** bands, sometimes alongside a broad increase in gamma globulins as a delayed response.
*   **Pathology:** Tissue injury and acute infections trigger the liver to secrete [[acute phase proteins]] (e.g., haptoglobin, alpha-1 antitrypsin, C-reactive protein) which migrate in the alpha-1 and alpha-2 zones.

#### 5. Alpha-1 Antitrypsin Deficiency
*   **Pattern Change:** The **alpha-1 globulin** band is extremely thin, flat, or completely absent.
*   **Pathology:** This genetic deficiency leads to the lack of alpha-1 antitrypsin (which normally accounts for >90% of the alpha-1 band). It is strongly associated with early-onset panacinar emphysema and liver cirrhosis.

#### 6. Primary Immune Deficiency (Hypogammaglobulinemia)
*   **Pattern Change:** The **gamma globulin** fraction is significantly diminished or completely flat.
*   **Pathology:** Seen in conditions like X-linked agammaglobulinemia (Bruton's) or chronic lymphatic leukemia, where there is a failure to produce sufficient immunoglobulins.

> [!warning] Diagram Alert
> Line graphs comparing densitometry scans of Normal Serum, Multiple Myeloma (M-spike), Hepatic Cirrhosis (Beta-gamma bridge), and Nephrotic Syndrome (Alpha-2 spike)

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
