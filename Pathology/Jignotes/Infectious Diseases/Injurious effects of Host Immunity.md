---
status: pending
tags: []
  [
    Host_Immunity,
    Immunopathology,
    Infectious_Diseases,
    Molecular_Mimicry,
    Immune_Complexes,
    Type_III_Hypersensitivity,
    Type_IV_Hypersensitivity,
    Granulomatous_Inflammation,
    Cytokine_Storm,
    Viral_Hepatitis,
  ]
subject: Pathology
topic: Infectious Diseases
up: 253
---

# Injurious effects of Host Immunity

### Injurious Effects of Host Immunity in Infectious Diseases

While the host immune response is essential for the eradication of invading pathogens, it is often a double-edged sword. In many infectious diseases, the clinical manifestations and tissue damage are not directly caused by the microbial agent itself (e.g., via exotoxins or direct cytopathic effects), but rather by the robust and sometimes misdirected immune reaction mounted by the host. The absence of an immune response in immunocompromised patients may actually reduce specific types of tissue damage induced by certain infections, highlighting the primary role of `host immunity in pathogenesis.

The injurious effects of the immune response can be broadly categorized into several distinct pathophysiologic mechanisms:

#### 1. Cell-Mediated Tissue Destruction (Cytotoxic T-Cell Response)

In certain viral infections, the virus does not possess direct cytopathic properties. Instead, tissue damage is inflicted by the host's own `CD8+ cytotoxic T lymphocytes and natural killer (NK) cells attempting to eradicate the infected cells.

- **Hepatitis B and C:** Neither Hepatitis B virus (HBV) nor Hepatitis C virus (HCV) is directly toxic to [[Bilirubin Metabolism|hepatocytes]]. The extensive `hepatocellular necrosis and subsequent `cirrhosis are the direct result of the cell-mediated immune response targeting viral antigens expressed on the surface of infected liver cells.

#### 2. Molecular Mimicry (Cross-Reacting Antibodies)

Sometimes, the host mounts an appropriate humoral response against a pathogen, but the microbial antigens share structural similarities with normal host tissues.

- **Rheumatic Heart Disease:** Antibodies and [[T cells]] generated against the `M protein of [[Streptococcus pyogenes]] cross-react with endogenous `cardiac proteins (such as myosin). This misdirected attack leads to acute [[rheumatic fever]] and can eventually cause permanent valvular damage resulting in [[rheumatic heart disease]].

> [!warning] Diagram Alert
> Flowchart demonstrating the concept of molecular mimicry leading to rheumatic heart disease, showing streptococcal infection, antibody generation, and cross-reaction with cardiac valves

#### 3. Immune Complex-Mediated Damage (Type III Hypersensitivity)

During an infection, copious amounts of antibodies are produced, which bind to freely circulating microbial antigens to form immune complexes. If these complexes are not adequately cleared, they deposit in vascular beds and filtration membranes, triggering complement activation and destructive inflammation.

- **Poststreptococcal Glomerulonephritis (PSGN):** Antistreptococcal antibodies combine with streptococcal antigens to form complexes that deposit in the `renal glomeruli. This initiates a localized inflammatory cascade (involving complement activation and neutrophil recruitment), severely damaging the `glomerular basement membrane and leading to [[nephritic syndrome]].

#### 4. Delayed (Type IV) Hypersensitivity and Granulomatous Inflammation

Chronic infections by intracellular pathogens often lead to a persistent `T-cell mediated hypersensitivity response.

- **Tuberculosis:** [[Mycobacterium tuberculosis]] does not secrete any known [[Mechanisms of Bacterial Injury#Endotoxins|endotoxins]] or [[Mechanisms of Bacterial Injury#Exotoxins|exotoxins]]. The characteristic caseous necrosis, lung cavitation, and severe tissue destruction seen in [[Tuberculosis#Pulmonary Tuberculosis|pulmonary tuberculosis]] are entirely collateral damage caused by the host's `Th1 cells and hyperactivated [[macrophages]]. While [[granulomatous inflammation]] walls off the infection, the release of reactive oxygen species and lysosomal enzymes severely damages the surrounding lung parenchyma.

#### 5. Systemic Inflammatory Response Syndrome (SIRS) and Cytokine Storm

When the immune system detects massive amounts of pathogen-associated molecular patterns (like bacterial endotoxins), `macrophages` and other immune cells release overwhelming quantities of systemic [[Cytokines|cytokines]] (such as TNF, IL-1, and IL-6).

- **Sepsis and Septic Shock:** This massive `cytokine storm induces systemic vasodilation, profound hypotension, widespread endothelial injury, and disseminated intravascular coagulation (DIC). In this scenario, the immune system's overreaction leads to catastrophic multiorgan failure and potentially death.

### Summary of Immune-Mediated Tissue Injury in Infections

| Pathogenic Mechanism                | Offending Microorganism                                | Resulting Disease / Complication                          | Target Tissue Destroyed               |
| :---------------------------------- | :----------------------------------------------------- | :-------------------------------------------------------- | :------------------------------------ |
| **Cytotoxic Cell-Mediated Killing** | `Hepatitis B virus, [[Hepatitis C\|Hepatitis C virus]] | `Viral hepatitis, `Cirrhosis`                             | `Hepatocytes`                         |
| **Molecular Mimicry**               | `Streptococcus pyogenes` (Group A Strep)               | `Rheumatic heart disease`                                 | `Myocardium, `Heart valves            |
| **Immune Complex Deposition**       | `Streptococcus pyogenes`                               | `Poststreptococcal glomerulonephritis                     | `Renal glomeruli`                     |
| **Granulomatous Hypersensitivity**  | `Mycobacterium tuberculosis`                           | `Cavitary pulmonary tuberculosis                          | `Lung parenchyma                      |
| **Cytokine Storm**                  | Gram-negative and Gram-positive bacteria               | [[Septic shock]], [[Respiratory distress syndrome\|ARDS]] | Systemic endothelium, Multiple organs |

### ðŸ§  Mnemonic to Remember

To recall the major ways the host immune system causes injury during infections, remember **HITS**:

- **H**epatocyte lysis (Cell-mediated killing in HBV/HCV)
- **I**mmune complexes (Type III hypersensitivity, e.g., PSGN)
- **T**issue necrosis via granulomas (Type IV hypersensitivity, e.g., Tuberculosis)
- **S**tructural mimicry (Cross-reacting antibodies, e.g., Rheumatic Fever)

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
