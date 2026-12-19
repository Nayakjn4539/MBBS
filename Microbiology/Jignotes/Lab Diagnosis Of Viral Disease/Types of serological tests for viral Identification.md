---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Viral Disease
up: 188
---
# Types of Serological Tests for Viral Identification

[[Syphilis#Serological Tests|Serological tests]] (or immunoassays) are essential diagnostic tools in the clinical laboratory that utilize the highly specific interaction between a viral antigen and an [[Antibody]]. These assays are broadly categorized into detecting the presence of specific viral antigens in patient samples or identifying the host's immune response via antibody detection.

### Diagnostic Principles of Viral Serology
*   **[[Streptococcus pyogenes#Antigen Detection|Antigen Detection]]**: Identifies specific viral proteins circulating in the patient's body fluids, indicating an active viral replication and current infection.
*   **Antibody Detection**: 
    *   **[[IgM]] (IgM)**: Appears early in the disease course; its presence is a strong indicator of an acute or recent viral infection.
    *   **[[IgG]] (IgG)**: Appears later in the disease and persists for years or life; indicates past infection, chronic infection, or protective immunity. A four-fold rise in the IgG titer between paired acute and convalescent sera confirms a recent infection.

> [!warning] Diagram Alert
> Flowchart illustrating the time course of IgM and IgG antibody responses following acute viral infection

---

### Classification of Serological Tests
Serological tests for viral diagnosis are broadly divided into conventional techniques and newer, highly sensitive diagnostic formats.

#### 1. Conventional Techniques
These are the classical methods that rely on observable physical reactions like agglutination or cell survival.

*   **Hemagglutination Inhibition Test (HAI)**: 
    *   **Principle**: Certain viruses possess hemagglutinin antigens that naturally clump red blood cells (e.g., [[Influenza virus]], [[Rubella virus]]). If a patient's serum contains specific antibodies against the virus, these antibodies bind to the virus and *inhibit* the agglutination of red blood cells.
*   **Viral Neutralization Test**:
    *   **Principle**: Detects the presence of neutralizing antibodies in the patient's serum. The serum is mixed with a live viral suspension and inoculated into a susceptible cell culture or animal host; if specific antibodies are present, they neutralize the virus, preventing cell death or cytopathic effects.
*   **Complement Fixation Test (CFT)**:
    *   **Principle**: Utilizes the [[complement system]]. If an antigen-antibody complex forms in the patient's serum, it binds (fixes) the added complement, leaving no free complement to lyse a subsequently added indicator system (sheep RBCs). 

#### 2. Newer Diagnostic Formats
These techniques use a detector molecule (label) tagged to an antigen or antibody to produce a highly visible, measurable effect. 

*   **[[Enzyme-Linked Immunosorbent Assay]] (ELISA)**:
    *   **Mechanism**: Uses enzyme-labeled antibodies or antigens. Upon addition of a specific substrate, the enzyme catalyzes a reaction that produces a color change. The intensity of the color is directly proportional to the amount of bound antigen or antibody.
    *   **Utility**: Widely used for detecting HIV antibodies, Hepatitis B markers, and Rotavirus antigens. 
*   **[[Immunofluorescence Assay]] (IFA)**:
    *   **Mechanism**: Employs antibodies tagged with fluorescent dyes (like fluorescein). When viewed under a [[fluorescent microscope]], the bound complexes emit visible light.
    *   **Direct IFA**: Detects viral antigens directly in tissue samples (e.g., detecting Rabies virus antigens in brain smears or corneal scrapings).
    *   **Indirect IFA**: Detects specific viral antibodies in patient serum.
*   **[[HIV  AIDS|Western Blot]]**:
    *   **Mechanism**: Viral proteins are separated by molecular weight using gel electrophoresis, transferred to a nitrocellulose membrane, and reacted with patient serum.
    *   **Utility**: Highly specific and acts as a gold-standard confirmatory test for identifying antibodies against specific viral proteins, such as in HIV and [[Hepatitis C]] infections.
*   **Immunochromatographic Test (ICT)**:
    *   **Mechanism**: Also known as lateral flow assays or rapid tests. The patient sample flows laterally across a nitrocellulose membrane via capillary action, reacting with colloidal gold or silver-labeled antibodies to produce a visible colored line.
    *   **Utility**: Very simple, requires no sophisticated equipment, and yields results in 10-20 minutes. Used for rapid detection of [[Viral Hepatitis B and C\|Hepatitis B surface antigen]] (HBsAg), HIV antibodies, and Dengue NS1 antigen.
*   **Chemiluminescence-Linked Immunoassay (CLIA)**:
    *   **Mechanism**: Similar to ELISA but uses a chemical label that emits light instead of a color change when the antigen-antibody reaction occurs. Highly sensitive and automated.
*   **[[Radioimmunoassay]] (RIA)**:
    *   **Mechanism**: Uses radioactive isotopes for labeling. Highly sensitive for quantitative detection of viral antigens like [[Hepatitis B|HBsAg]]. 
    *   *Note*: Its clinical use is declining due to the radiation hazards associated with handling isotopes.

---

### Comparison of Key Serological Formats

| Test Category | Target Detected | Label/Marker Used | Common Clinical Applications |
| :--- | :--- | :--- | :--- |
| **[[Enzyme-Linked Immunosorbent Assay\|ELISA]]** | Antibodies / Antigens | Enzyme (e.g., peroxidase) | HIV screening, Hepatitis B virus, [[Hepatitis C\|Hepatitis C virus]] |
| **[[Immunofluorescence]] (IFA)** | Antibodies / Antigens | Fluorescent dye | [[Rabies virus]] detection, [[Respiratory syncytial virus]] |
| **Western Blot** | Antibodies | Enzyme-linked secondary antibody | HIV confirmatory test, Hepatitis C virus |
| **Immunochromatographic Test** | Antibodies / Antigens | Colloidal gold / silver | Rapid HBsAg detection, Point-of-care HIV tests |
| **Radioimmunoassay** | Antigens (Quantitative) | Radioactive isotopes | High-sensitivity viral antigen quantification |

> **Mnemonic to remember Newer Serological Tests:**
> **"WICER"** (Wiser)
> **W** - Western Blot
> **I** - Immunofluorescence Assay / Immunochromatographic Test
> **C** - Chemiluminescence-Linked Immunoassay (CLIA)
> **E** - Enzyme-Linked Immunosorbent Assay (ELISA)
> **R** - Radioimmunoassay (RIA)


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
