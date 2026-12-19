---
status: pending
tags: []
subject: Obstetrics
topic: Fundamentals Of Reproduction
up: 12
---
# Gametogenesis - Male (Spermatogenesis)

Male gametogenesis, or **spermatogenesis**, is the process by which primitive, diploid primordial male germ cells (_spermatogonia_) develop, undergo meiotic reduction, and differentiate into highly specialized haploid male gametes called **spermatozoa**.

---

## 1. Key Timelines and Overview

- **Site of Production:** Epithelium of the **seminiferous tubules** in the testes.
- **Initiation:** Begins at **puberty** under the influence of rising gonadotropin levels.
- **Total Duration of Spermatogenesis:** Approximately **$70–75$ days** (~74 days).
- **Total Time for Mature Sperm Formation:** Approximately **$90$ days** (~3 months), which includes spermatogenesis ($74$ days) plus epididymal transit and maturation ($12–14$ days).
- **Spermiogenesis Duration:** $10–14$ days.
- **Epididymal Transit and Maturation Time:** $10–14$ days.
- **Sperm Fertilizable Lifespan:** $48–72$ hours inside the female genital tract.

>[!Warning] Diagram alert:
> Schematic timeline and summary flowchart of male gametogenesis showing stage durations from spermatogonia to mature spermatozoa.

---

## 2. Embryological Origin & Structural Organization of Testis

### Embryological Origin

1. **Primordial Germ Cells (PGCs):** Originate from the **epiblast / ectoderm** of the yolk sac near the 3rd week of intrauterine life.
2. **Migration:** PGCs migrate along the dorsal mesentery of the hindgut into the **genital ridge** by the 4th to 6th week of gestation.
3. **Sex Differentiation:** Directed by the **SRY gene** (_Sex-determining Region Y_) located on the short arm of the Y chromosome ($Yp$). The SRY gene directs the bipotential gonad to differentiate into testes at around 7 weeks.

### Compartmentalization of Seminiferous Tubules
The seminiferous tubule epithelium is divided into two distinct anatomical compartments separated by the **Blood-Testis Barrier** (formed by tight junctional complexes between adjacent Sertoli cells):

|Compartment|Location & Environment|Cell Types Present|
|:--|:--|:--|
|**Basal Compartment**|Outside the blood-testis barrier, adjacent to the basement membrane|Spermatogonia (Type A and Type B), early Primary Spermatocytes|
|**Adluminal Compartment**|Inside the blood-testis barrier, facing the tubule lumen|Late Primary Spermatocytes, Secondary Spermatocytes, Spermatids, Spermatozoa|

---

## 3. Stages of Male Gametogenesis
Spermatogenesis is divided into three consecutive functional phases: **Spermatocytogenesis (Mitosis)**, **Meiosis**, and **Spermiogenesis (Differentiation)**.

> [!Warning] Diagram alert: 
> Detailed cellular diagram showing the successive stages of male germ cell division from type A spermatogonia to primary spermatocyte secondary spermatocyte spermatid and mature spermatozoon.

```mermaid
flowchart TD
    A["Type A Spermatogonia (46, XY) [2n]"] -->|"Mitotic self-renewal & division"| B["Type B Spermatogonia (46, XY) [2n]"]
    B -->|"Mitosis"| C["Primary Spermatocyte (46, XY) [2n DNA, 4n Content]"]

    %% 1. Establish the clean downward lines from the parent node
    C -->|"Meiosis I - Reduction Division"| Sec1["Secondary Spermatocyte (23, X) [1n]"]
    C --> Sec2["Secondary Spermatocyte (23, Y) [1n]"]

    %% 2. Force strict vertical stacking using invisible links
    Sec1 ~~~ Sec2

    %% 1. Establish the clean downward lines from the parent node
    Sec1 -->|"Meiosis II - Equational"| Sp1["Spermatid (23, X)"]
    Sec1 --> Sp2["Spermatid (23, X)"]
    Sec2 --> Sp3["Spermatid (23, Y)"]
    Sec2 --> Sp4["Spermatid (23, Y)"]

    %% 2. Force strict vertical stacking using invisible links
    Sp1 ~~~ Sp2
    Sp2 ~~~ Sp3
    Sp3 ~~~ Sp4

    %% 1. Establish the clean downward lines from the parent node
    Sp1 -->|"Spermiogenesis"| Sz1["Spermatozoon"]
    Sp2 --> Sz2["Spermatozoon"]
    Sp3 --> Sz3["Spermatozoon"]
    Sp4 --> Sz4["Spermatozoon"]

    %% 2. Force strict vertical stacking using invisible links
    Sz1 ~~~ Sz2
    Sz2 ~~~ Sz3
    Sz3 ~~~ Sz4
```

### Phase 1: Spermatocytogenesis (Mitotic Phase)
- **Type A Spermatogonia ($46, XY$):** Serve as stem cells. They undergo mitotic division to maintain the stem cell pool (_A-dark_) and give rise to progenitor cells (_A-pale_).
- **Type B Spermatogonia ($46, XY$):** Arise from Type A pale spermatogonia and undergo final mitotic division to form **Primary Spermatocytes**.

### Phase 2: Meiotic Phase (Reduction Divisions)
1. **Primary Spermatocytes ($46, XY$):**
    - These are diploid cells containing $44$ autosomes and $XY$ sex chromosomes ($2n$ chromosome number, $4n$ DNA content).
    - They enter a prolonged **Prophase of Meiosis I** (lasting approximately $16$ days).
    - Completion of **Meiosis I (Reduction Division)** reduces the chromosome number from diploid ($46$) to haploid ($23$).
    - Yields **two Secondary Spermatocytes**.
2. **Secondary Spermatocytes ($23, X$ or $23, Y$):**
    - Haploid cells ($1n$ chromosome number, $2n$ DNA content).
    - Immediately enter **Meiosis II (Equational Division)** without an intervening interphase.
    - Meiosis II converts the two secondary spermatocytes into **four haploid Spermatids** ($23, X$ or $23, Y$).

### Phase 3: Spermiogenesis (Metamorphosis / Cytodifferentiation)
Spermiogenesis is the morphological transformation of a round, non-motile haploid spermatid into a motile, streamlined spermatozoon **without any cell division**.

#### Organellar Transformations during Spermiogenesis:
- **Nucleus:** Chromatin undergoes extreme condensation; forms the elongated **Sperm Head**.
- **Golgi Apparatus:** Fuses and forms the **Acrosomal Cap**, which covers the anterior two-thirds of the nucleus.
- **Centrioles:** The distal centriole elongates to form the **Axial Filament (Axoneme)** of the tail.
- **Mitochondria:** Migrate and align spirally around the proximal part of the axial filament to form the **Mitochondrial Sheath** in the **Middle Piece** (powerhouse for motility).
- **Cytoplasm:** Most of the excess cytoplasm is shed as **Residual Bodies of Regaud**, which are phagocytosed by Sertoli cells.

> **Mnemonic for Spermiogenesis Organelle Fate:**
> 
> - **G**olgi $\rightarrow$ **A**crosome (**G**reat **A**crosome)
> - **M**itochondria $\rightarrow$ **M**iddle Piece (**M** & **M**)
> - **C**entriole $\rightarrow$ **A**xial Filament (**C**entriole **A**xle)
> - **N**ucleus $\rightarrow$ **H**ead (**N**ew **H**ead)

### Phase 4: Spermiation
The process of release of mature spermatozoa from the cytoplasmic pockets of Sertoli cells into the lumen of the seminiferous tubules.

---

## 4. Structure of a Mature Spermatozoon

A mature human spermatozoon is a microscopic, highly motile cell measuring approximately **$50–60\text{ }\mu\text{m}$** in total length.

> [!Warning] Diagram alert: 
> Detailed structural drawing of a mature human spermatozoon highlighting the head acrosomal cap nucleus neck middle piece with mitochondrial sheath principal piece and end piece.
![Sperm|368](https://ars.els-cdn.com/content/image/3-s2.0-B9780128236772002312-f00231-02-9780128236772.jpg)
### Microscopic Anatomy:
1. **Head ($4–5\text{ }\mu\text{m}$):**
    - Contains condensed, genetically inactive haploid nucleus ($23, X$ or $23, Y$).
    - Covered anteriorly by the **Acrosomal Cap**, which contains hydrolytic enzymes (**hyaluronidase, acrosin, proacrosin**) necessary to penetrate the corona radiata and zona pellucida of the oocyte.
2. **Tail / Flagellum ($45–50\text{ }\mu\text{m}$):** Divided into 4 distinct regions:
    - **Neck:** Short junctional zone containing the proximal and distal centrioles.
    - **Middle Piece:** Contains the axial filament surrounded by a spiral arrangement of mitochondria that generate ATP for tail movement.
    - **Principal Piece:** Longest segment of the tail; consists of the central axoneme ($9+2$ array of microtubule doublets) surrounded by a fibrous sheath.
    - **End Piece:** Terminal portion containing only the bare central axoneme covered by plasma membrane.

---

## 5. Post-Testicular Maturation & Capacitation
```mermaid
flowchart TD
    %% Post-Testicular Maturation & Capacitation Pathway
    A["Seminiferous Tubules"] -->|"Spermiation"| B["Proximal Epididymis"]
    B -->|"Structural Maturity"| C["Distal Epididymis"]
    C -->|"Motility Attained"| D["Female Reproductive Tract"]
    D -->|"Capacitation: 6-8 hrs"| E["Hypermotile Sperm Capable of Fertilization"]

    %% Node Styling
    classDef default fill:#f9f9f9,stroke:#333,stroke-width:1px;
    classDef startNode fill:#e8f5e9,stroke:#2e7d32,stroke-width:1.5px;
    classDef endNode fill:#e3f2fd,stroke:#1565c0,stroke-width:2px;

    class A startNode;
    class E endNode;
```

### Epididymal Maturation
Spermatozoa leaving the testis are non-motile and incapable of fertilizing an ovum. They undergo functional maturation during transit through the epididymis ($10–14$ days):
- **Proximal Epididymis:** Sperms attain **structural maturity**.
- **Distal Epididymis:** Sperms attain **forward progressive motility**.

### Sperm Capacitation
Capacitation is the physiological preparation phase that spermatozoa must undergo inside the female reproductive tract to gain fertilizing capability.
- **Site:** Female reproductive tract (begins in the cervix, completed in the ampulla of the fallopian tube).
- **Duration:** $6–8$ hours in vivo ($2–6$ hours in simple culture media).
- **Biochemical Changes:**
    1. Removal of glycoprotein coat and seminal plasma proteins from the acrosomal surface.
    2. Efflux of membrane cholesterol, leading to increased plasma membrane fluidity.
    3. Influx of $Ca^{2+}$ and cyclic AMP-dependent protein phosphorylation, causing **hypermotility** (whiplash movement).
    4. Prepares sperm for the **Acrosome Reaction** upon binding to Zona Protein 3 ($ZP_3$).

---

## 6. Hormonal Regulation of Male Gametogenesis
Spermatogenesis is tightly controlled by the **Hypothalamic-Pituitary-Gonadal (HPG) Axis**.

> [!Warning] Diagram alert: 
> Flowchart illustrating the hypothalamic pituitary testicular axis highlighting GnRH release FSH action on Sertoli cells LH action on Leydig cells and negative feedback loops.

```mermaid
flowchart TD
    Hypothalamus["Hypothalamus"]
    AP["Anterior Pituitary"]
    Sertoli["Sertoli Cells"]
    Leydig["Leydig Cells"]
    ABP["ABP & Factors"]
    Inhibin["Inhibin B"]
    Testosterone["Testosterone"]
    Spermatogenesis["Spermatogenesis"]

    Hypothalamus -- "Pulsatile GnRH" --> AP

    %% 1. Establish the clean downward lines from the parent node
    AP -- "FSH" --> Sertoli
    AP -- "LH / ICSH" --> Leydig

    %% 2. Force strict vertical stacking using invisible links
    Sertoli ~~~ Leydig

    %% 1. Establish the clean downward lines from Sertoli Cells
    Sertoli --> ABP
    Sertoli --> Inhibin

    %% 2. Force strict vertical stacking using invisible links
    ABP ~~~ Inhibin

    Leydig --> Testosterone

    ABP --> Spermatogenesis
    Testosterone --> Spermatogenesis

    Inhibin -- "(-) Feedback" --> AP
```

1. **GnRH (Hypothalamus):** Secreted in a pulsatile manner into the hypophyseal portal system to stimulate gonadotrophs in the anterior pituitary.
2. **FSH (Follicle-Stimulating Hormone):**
    - Acts on **Sertoli Cells** via membrane receptors.
    - Stimulates the synthesis of **Androgen-Binding Protein (ABP)**, which concentrates testosterone inside the seminiferous tubules.
    - Secretes **Inhibin B**, which exerts selective negative feedback on FSH release from the anterior pituitary.
3. **LH / ICSH (Luteinizing Hormone / Interstitial Cell-Stimulating Hormone):**
    - Acts on **Leydig Cells** in the testicular interstitium.
    - Stimulates cholesterol conversion to **Testosterone**.
4. **Intratesticular Testosterone:** High intratesticular concentrations of testosterone (maintained by ABP) are essential for initiating and sustaining spermatogenesis.

> **Mnemonic for Gonadotropin Targets:**
> 
> - **FSH** $\rightarrow$ **S**ertoli cells $\rightarrow$ **S**permatogenesis (**S** & **S**)
> - **LH** $\rightarrow$ **L**eydig cells $\rightarrow$ **L**ipid / Testosterone synthesis (**L** & **L**)

---

## 7. Semen Analysis and Clinical Correlations

Semen analysis is the primary diagnostic investigation for male factor infertility.

### Sample Collection Guidelines:

- Recommended duration of sexual abstinence: **$2–7$ days** (ideally $2–3$ days).
- Sample collection method: Masturbation directly into a sterile, non-toxic container.
- Transport time: Must reach the laboratory within **$30–60$ minutes**.
- Liquefaction time: Semen liquefies within $15–30$ minutes via prostatic proteolytic enzymes.

### WHO Semen Analysis Reference Values

| Parameter                                           | WHO 2010 Lower Reference Limits   |
| :-------------------------------------------------- | :-------------------------------- |
| **Ejaculate Volume**                                | $\ge 1.5\text{ mL}$               |
| **pH**                                              | $\ge 7.2$ ($7.2–7.8$)             |
| **Sperm Concentration**                             | $\ge 15\text{ million/mL}$        |
| **Total Sperm Number**                              | $\ge 39\text{ million/ejaculate}$ |
| **Progressive Motility**                            | $\ge 32\%$                        |
| **Total Motility (Progressive + Non-progressive)**  | $\ge 40\%$                        |
| **Morphology (Strict Tygerberg Criteria)**          | $\ge 4\%$ normal forms            |
| **Viability (Eosin Stain / Hypo-osmotic Swelling)** | $\ge 58\%$ alive                  |
| **White Blood Cells (Leukocytes)**                  | $< 1\text{ million/mL}$           |

---

### Standard Clinical Terminology
- **Normozoospermia:** All semen parameters within normal limits.
- **Aspermia:** Complete absence of semen ejaculate.
- **Azoospermia:** Complete absence of spermatozoa in the ejaculate.
- **Oligozoospermia:** Sperm concentration $< 15\text{ million/mL}$.
- **Asthenozoospermia:** Progressive motility $< 32\%$.
- **Teratozoospermia:** Normal morphology $< 4\%$.
- **Oligoasthenoteratozoospermia (OAT):** All three major parameters (concentration, motility, morphology) are abnormal.
- **Necrozoospermia:** All spermatozoa are non-viable or non-motile.
- **Leukocytospermia:** White blood cell count $> 1\text{ million/mL}$ in semen.

---

### Diagnostic Workup of Azoospermia using Serum FSH
Serum FSH levels help differentiate between pretesticular, testicular, and posttesticular (obstructive) causes of azoospermia:

|Diagnostic Findings|Etiology / Level of Defect|Typical Causes|
|:--|:--|:--|
|**Low FSH, Low LH, Low Testosterone**|**Pretesticular Cause** (Hypogonadotropic Hypogonadism)|Kallmann syndrome, pituitary tumors, hyperprolactinemia|
|**High FSH, High LH, Low Testosterone**|**Testicular Cause** (Primary Testicular Failure)|Klinefelter syndrome ($47, XXY$), mumps orchitis, cryptorchidism, chemotherapy|
|**Normal FSH, Normal LH, Normal Testosterone**|**Posttesticular Cause** (Obstructive Azoospermia)|Vasectomy, congenital bilateral absence of vas deferens (CBAVD - associated with CFTR mutation), ejaculatory duct obstruction|

---

## 8. Summary Comparison: Spermatogenesis vs Oogenesis

|Feature|Male Gametogenesis (Spermatogenesis)|Female Gametogenesis (Oogenesis)|
|:--|:--|:--|
|**Onset**|Initiated at puberty|Initiated in intrauterine life (at $6–8$ weeks gestation)|
|**Continuity**|Continuous process throughout adult life|Discontinuous; arrested twice (Prophase I diplotene & Metaphase II)|
|**Meiotic Arrests**|None; meiotic divisions complete without interruption|Arrested in **Diplotene of Prophase I** until puberty; arrested in **Metaphase II** until fertilization|
|**Number of Functional Gametes per Primary Germ Cell**|$1\text{ Primary Spermatocyte} \rightarrow \mathbf{4\text{ functional spermatozoa}}$|$1\text{ Primary Oocyte} \rightarrow \mathbf{1\text{ mature ovum}} + 3\text{ polar bodies}$|
|**Cytokinesis**|Equal cytoplasmic division|Markedly unequal cytoplasmic division|
|**Motility**|Gametes are highly motile|Gamete is non-motile|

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
