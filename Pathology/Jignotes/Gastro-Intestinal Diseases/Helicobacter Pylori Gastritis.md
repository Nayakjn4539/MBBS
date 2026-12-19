---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 577
---

# Helicobacter Pylori Gastritis

[[Helicobacter pylori]] is the most common cause of chronic gastritis (accounting for up to 90% of cases). It is a Gram-negative bacillus that predominantly colonizes the gastric antrum and initiates a chronic inflammatory response that can progress to [[peptic ulcer disease]], [[gastric adenocarcinoma]], and MALT lymphoma.

#### Microbiology and Characteristics
*   **Morphology:** Spiral-shaped or curved, flagellated Gram-negative bacillus. 
*   **Behavior:** Non-invasive and non-sporing. It resides in the superficial mucus layer among the [[microvilli]] of the surface epithelial cells.
*   **Key Enzyme:** Highly urease positive, which is critical for its survival in the acidic gastric environment. 

#### Pathogenesis of Mucosal Injury
The damage to the gastric mucosa is driven by a combination of bacterial virulence factors and the host's robust inflammatory response. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Helicobacter pylori induced gastric injury, showing the interplay between bacterial virulence factors like urease, VacA, CagA and the host inflammatory response leading to chronic gastritis and its sequelae

**Bacterial Virulence Factors:**
*   **Urease:** Generates [[ammonia]] from urea, which neutralizes gastric acid around the bacteria, allowing it to survive. The ammonia directly damages the surface epithelial cells.
*   **Protease and Phospholipase:** Degrade the protective glycoprotein complexes of the gastric mucus, exposing the underlying epithelium to acid-peptic digestion.
*   **Cytotoxin-associated gene A (CagA):** A highly immunogenic protein injected into the host cells that mimics unregulated growth factor stimulation, heavily implicated in oncogenesis (especially gastric adenocarcinoma).
*   **Vacuolating cytotoxin A (VacA):** Induces cellular injury, apoptosis, and elaboration of proinflammatory cytokines.

*Mnemonic for H. pylori Virulence Factors:* **U P**uke **V**ery **C**onstantly
*   **U**rease
*   **P**roteases / Phospholipases
*   **V**acA
*   **C**agA

**Host Factors:**
*   Infected [[Simple diffusion\|epithelial cells]] release a cascade of [[Cytokines\|cytokines]] (such as [[Cytokines|IL-1]], IL-6, IL-8, and [[Biological DMARDs TNF-alpha inhibitors\|TNF-alpha]]).
*   IL-8 is a potent chemotactic factor that strongly recruits [[Leukocyte Classification#Neutrophils|neutrophils]], creating intense active inflammation superimposed on a chronic background.

#### Morphological Features
**Gross / Endoscopic Findings:**
*   The gastric mucosa appears erythematous, oedematous, and nodular.
*   The pyloric antrum is the most frequently and severely affected region.

**Microscopic / Histopathological Findings:**
*   **Location of Organisms:** Organisms are seen clustered in the superficial mucus overlying the surface epithelium or within the gastric pits. They do *not* invade the underlying tissue and are completely absent in areas that have undergone intestinal metaplasia.
*   **Inflammatory Infiltrate:** 
    *   *Superficial:* Neutrophils infiltrating the epithelium and gastric glands (indicating active inflammation or "active gastritis"). Collection of neutrophils in the crypts can form crypt abscesses.
    *   *Deep / Lamina Propria:* Dense collections of [[lymphocytes]], plasma cells, and [[macrophages]].
*   **Lymphoid Follicles:** The presence of prominent lymphoid aggregates with germinal centers in the lamina propria is a hallmark feature (gastric mucosa normally lacks organized lymphoid tissue).
*   **Mucosal Changes:** Long-standing cases show gastric atrophy (loss of glands) and intestinal metaplasia (replacement of gastric epithelium with intestinal-type goblet cells).

#### Laboratory Diagnosis
Testing for Helicobacter pylori is divided into invasive (requiring endoscopy) and non-invasive methods. 

| Diagnostic Category | Specific Test | Clinical Utility and Notes |
| :--- | :--- | :--- |
| **Invasive Tests** | **Endoscopic biopsy** | Gold standard. Detects organisms directly and evaluates the degree of gastric atrophy and dysplasia. |
| | **Special stains** | Organisms are difficult to see on routine H&E. Highlighted by **Giemsa stain**, **[[Bartonella Henselae\|Warthin-Starry stain]]** (silver stain), and **Steiner silver stain**. |
| | **Biopsy urease test** | Rapid, simple test where biopsy tissue is placed in urea broth; color change indicates the presence of ammonia (urease activity). |
| | **Bacterial culture** | Time-consuming but essential for determining antibiotic sensitivity in resistant cases. |
| **Non-Invasive Tests**| **Urea breath test** | Patient ingests 14C-labeled urea. Bacterial urease converts it to labeled CO2, which is exhaled and measured. Highly sensitive for detecting active infection and proving eradication post-treatment. |
| | **Fecal antigen test** | Detects bacterial antigens in the stool. Excellent for initial diagnosis and verifying cure. |
| | **Serologic tests** | Detects IgG antibodies (e.g., via ELISA). Good for epidemiological screening but cannot distinguish between past (cured) and active current infections. |

*Mnemonic for H. pylori Stains:* **W**e **G**ot **S**ilver
*   **W**arthin-Starry stain
*   **G**iemsa stain
*   **S**teiner silver stain

#### Complications and Sequelae
If left untreated, chronic Helicobacter pylori infection can lead to severe gastrointestinal complications:
1.  **Peptic Ulcer Disease (PUD):** It is the causative agent in over 90% of [[duodenal ulcers]] and 70-80% of gastric ulcers.
2.  **Gastric Adenocarcinoma:** Chronic inflammation drives the progression from chronic gastritis $\rightarrow$ gastric atrophy $\rightarrow$ intestinal metaplasia $\rightarrow$ dysplasia $\rightarrow$ intestinal type gastric adenocarcinoma. 
3.  **Extranodal marginal zone B-cell lymphoma (MALToma):** Chronic antigenic stimulation by *H. pylori* triggers polyclonal B-cell proliferation, which can acquire genetic mutations (e.g., t(11;18)) and evolve into a monoclonal MALT lymphoma. *Note: Eradication of the bacteria with antibiotics can often cure early-stage MALTomas.*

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
