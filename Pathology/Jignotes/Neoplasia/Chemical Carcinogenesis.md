---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 237
---

# Chemical Carcinogenesis

### Stages of Chemical Carcinogenesis

Chemical carcinogenesis is a multistep process characterized by the sequential accumulation of genetic and epigenetic changes. The induction of [[Molecualr Basis of Cancer|cancer]] by chemicals classically involves two distinct stages: Initiation and Promotion. 

> [!warning] Diagram Alert
> Flowchart demonstrating the multistep process of chemical carcinogenesis showing normal cell to initiated cell (via initiator), then to preneoplastic clone (via promoter), and finally malignant neoplasm

*   **Initiation**:
    *   Involves exposure of normal cells to a sufficient dose of a carcinogenic agent (an **initiator**) that causes non-lethal, permanent genetic damage ([[Mutations|mutation]]).
    *   The first mutation that starts the cell on the path to malignancy is referred to as the initiating mutation.
    *   Initiation alone is not sufficient for tumour formation.
*   **Promotion**:
    *   Involves the exposure of initiated cells to agents called **promoters**.
    *   Promoters themselves are non-mutagenic (do not cause DNA damage) but induce cellular proliferation and clonal expansion of the mutated cell.
    *   Application of promoters must *follow* the initiating event; applying promoters before initiators does not result in tumour formation.

#### Table: Contrasting Features of Initiators and Promoters
| Feature | Initiators | Promoters |
| :--- | :--- | :--- |
| **Mechanism** | Induce permanent genetic damage (DNA mutation) | Induce cellular proliferation and clonal expansion |
| **Reversibility** | Irreversible changes; has "memory" | Reversible changes |
| **Carcinogenicity** | Can act alone if dose is massive, but typically requires a promoter | Cannot induce tumours by themselves (non-carcinogenic alone) |
| **Examples** | Most chemical carcinogens, radiation | Hormones, phorbol esters |


### Classes of Chemical Carcinogens

Chemical carcinogens are highly reactive electrophiles (compounds with electron-deficient atoms) that react with electron-rich nucleophilic sites in DNA, RNA, and cellular proteins. They are divided into two major categories based on their need for metabolic activation.

#### 1. Direct-Acting Carcinogens
*   These are chemicals that require no metabolic conversion within the body to become active and induce cellular transformation.
*   They are generally weak carcinogens but are clinically highly significant.
*   **Examples**:
    *   **[[Alkylating agents]]**: Includes chemotherapeutic drugs (e.g., [[cyclophosphamide]], [[chlorambucil]], [[busulfan]], [[melphalan]]) used to treat various cancers. While they cure certain tumors, they can inadvertently cause secondary malignancies, most notably [[acute myeloid leukemia]] (AML).
    *   **Acylating agents**: Less clinically prominent, but function similarly.

#### 2. Indirect-Acting Carcinogens (Procarcinogens)
*   These require metabolic activation within the body to be converted into an active ultimate carcinogen.
*   The metabolic conversion is predominantly carried out by Cytochrome P-450 phase I enzymes in the liver.
*   The resulting intermediates are highly reactive electrophilic groups that form adducts with DNA, often mutating proto-oncogenes (like the RAS gene) or [[tumor suppressor genes]] (like the [[TP53 gene]]).

> **Mnemonic for Cytochrome P-450 activation:** 
> **P**rocarcinogens **P**repare in the **P**-450 system to **P**roduce **P**roblems.


### Key Chemical Carcinogens and Associated Cancers

A wide array of chemicals are established as potent carcinogens linked to specific human malignancies. 

#### Table: Environmental and Occupational Carcinogens
| Chemical Agent | Source / Exposure | Associated Malignancies |
| :--- | :--- | :--- |
| **Polycyclic aromatic hydrocarbons (PAHs)** | Tobacco smoke, fossil fuels, soot, smoked meats | [[Cancer Epidemiology\|Lung cancer]], oral cancer, scrotal cancer (historically in chimney sweeps) |
| **Aromatic amines & Azo dyes** | Rubber industries, aniline dyes (e.g., beta-naphthylamine, benzidine) | Bladder cancer (Transitional cell carcinoma), [[hepatocellular carcinoma]] |
| **Aflatoxin B1** | Naturally occurring product from the fungus *Aspergillus flavus* (found on improperly stored grains and peanuts) | Hepatocellular carcinoma |
| **Nitrosamines and amides** | Formed in the gut from nitrites used as food preservatives | [[Gastric adenocarcinoma]] |
| **Vinyl chloride** | Occupational exposure in the PVC plastics industry | Hepatic angiosarcoma |
| **[[Lung Carcinoma\|Asbestos]]** | Occupational exposure in construction, mining, roofing | Lung adenocarcinoma (most common), [[Malignant mesothelioma]] (most specific) |
| **[[Arsenic]]** | Soil, water, agricultural chemicals, smelting | [[Squamous cell carcinoma]] of skin, lung cancer, hepatic angiosarcoma |
| **Benzene** | Occupational exposure in printing, paint, dry cleaning, rubber industries | [[Leukemia]], specifically Acute myeloid leukemia (AML) |
| **[[Cadmium]]** | Occupational exposure, batteries | Prostate carcinoma |

> **Mnemonics for Carcinogen Associations:**
> *   **A flat**oxin B1 causes a **flat** **liver** (Hepatocellular carcinoma).
> *   **Vinyl** chloride creates **vinyl** pipes in the **liver** (Hepatic angiosarcoma).
> *   **Benz**ene goes to the **bone** marrow (Leukemia/AML).
> *   **N**itrosamines affect the **N**utritional tract (Gastric carcinoma).


### Testing for Carcinogenicity (Ames Test)

To determine if a chemical has carcinogenic potential, it is evaluated for its ability to induce genetic mutations. The most widely used laboratory assay is the **Ames' test**.

> [!warning] Diagram Alert
> Schematic representation of the Ames test showing the addition of a test chemical and liver homogenate to a culture of mutant Salmonella, followed by observation of colony growth on a histidine-free medium

*   **Principle**: The test evaluates the ability of a chemical to induce a reverse mutation in a mutant strain of *Salmonella typhimurium* that lacks the ability to synthesize the amino acid [[histidine]].
*   **Procedure**: 
    1. The mutant bacterial strains are incubated with the potential chemical carcinogen.
    2. A liver homogenate is added to the mixture to supply the mammalian enzymes (like Cytochrome P-450) necessary to convert a potential procarcinogen into an active ultimate carcinogen.
    3. The mixture is plated on a histidine-free culture medium.
*   **Interpretation**: If the chemical is mutagenic, it induces a mutation that restores the functional histidine gene. This is visually confirmed by the growth of bacterial colonies on the histidine-free medium. A vast majority of chemicals that test positive in the Ames test are also carcinogenic *in vivo*.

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
