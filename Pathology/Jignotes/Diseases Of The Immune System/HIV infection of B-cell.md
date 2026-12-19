---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 189
---

# HIV infection of B-cell

### B-Cell Involvement in HIV Infection

While the [[Human Immunodeficiency Virus]] (HIV) primarily exhibits tropism for CD4+ T cells, [[macrophages]], and [[dendritic cells]], it does not directly infect [[B lymphocytes]]. However, HIV infection induces profound secondary functional and structural abnormalities within the B-cell compartment, leading to marked activation, hyperplasia, and a significantly increased risk of developing aggressive malignancies.

#### 1. Polyclonal B-Cell Activation and Hyperplasia
Early in the course of HIV infection, the host immune system undergoes aberrant stimulation, leading to widespread B-cell abnormalities. 

*   **Pathogenesis:** The exact mechanism is multifactorial, partly driven by viral antigens, cytokines from activated macrophages, and loss of normal T-cell regulatory mechanisms. This results in the massive, uncontrolled proliferation of B-cells known as polyclonal B-cell activation.
*   **Laboratory Findings:** This uncoordinated B-cell activity clinically manifests as polyclonal hypergammaglobulinaemia (an elevation of multiple immunoglobulin classes in the serum).
*   **Morphologic Features:** 
    *   Biopsy specimens of enlarged [[lymph nodes]] in the early stages of HIV reveal marked hyperplasia of B-cell follicles.
    *   The follicles become abnormally enlarged and frequently take on highly irregular, serpiginous shapes.
    *   The surrounding mantle zones become attenuated (thinned out).
    *   The germinal centers become so enlarged that they impinge upon the interfollicular T-cell areas.
    *   This microscopic appearance is the morphologic reflection of persistent generalised lymphadenopathy seen clinically.

#### 2. Pathogenesis of B-Cell Lymphomas in HIV
Patients with [[Acquired Immunodeficiency Syndrome]] (AIDS) have a markedly increased incidence of [[lymphoma]], which is an AIDS-defining condition. Virtually all of these tumors originate from transformed B-cells. The development of these neoplasms is complex and involves multiple cooperating mechanisms:

*   **Germinal Center B-Cell Hyperplasia:** The profound germinal center B-cell hyperplasia that occurs early in the infection vastly increases the pool of proliferating B-cells. 
    *   Within normal germinal centers, B-cells undergo physiological DNA modifications, including class switching and somatic hypermutation of their immunoglobulin genes.
    *   Because these processes introduce breaks in the DNA and are inherently error-prone, the sheer volume of proliferating B-cells increases the statistical risk of acquiring lymphoma-initiating events, such as the translocation of oncogenes (e.g., into Ig gene loci).
*   **Viral Co-infections (Oncogenic Viruses):** The profound T-cell immunodeficiency allows normally latent oncogenic viruses to reactivate and drive B-cell transformation.
    *   **[[Epstein-Barr virus]] (EBV):** EBV is a potent B-cell mitogen. In the absence of adequate T-cell immune surveillance, EBV drives the uncontrolled proliferation of B-cells, contributing heavily to the development of [[Burkitt lymphoma]] and [[diffuse large B-cell lymphoma]].
    *   **Human herpesvirus-8 (HHV-8):** Also known as Kaposi sarcoma herpesvirus, HHV-8 is uniquely linked to rare B-cell lymphomas in AIDS patients. Specifically, it is associated with primary effusion lymphoma, a malignancy that presents as malignant effusions in body cavities. Notably, the tumor cells in primary effusion lymphoma are often co-infected with both EBV and HHV-8, representing an unusual cooperative oncogenesis.

> [!warning] Diagram Alert
> Flowchart demonstrating the pathogenesis of B-cell lymphomas in HIV infection, illustrating the interplay between early germinal center B-cell hyperplasia, somatic hypermutation errors causing oncogene translocations, and the synergistic effects of EBV and HHV-8 co-infections due to CD4+ T-cell depletion.

#### 3. Types of HIV-Associated B-Cell Lymphomas
The characteristic B-cell malignancies that arise in the setting of HIV/AIDS include:
*   **Burkitt lymphoma:** Often associated with MYC gene translocations and highly aggressive.
*   **Diffuse large B-cell lymphoma:** Including immunoblastic and centroblastic variants, which can arise systemically or as a primary lymphoma of the brain.
*   **Primary effusion lymphoma:** Presenting in body cavities (pleural, peritoneal, or pericardial spaces), strongly associated with HHV-8.
*   **Plasmablastic lymphoma of oral cavity type:** Occurring predominantly in the jaw and oral cavity of HIV-positive patients, showing monomorphic plasmablastic morphology and expressing markers like CD138 and CD38.

> **Mnemonic for B-cell involvement in HIV: "HAPP-B"**
> *   **H**yperplasia of B-cell follicles (early lymph node changes)
> *   **A**ntibodies increased (polyclonal hypergammaglobulinaemia)
> *   **P**ersistent generalised lymphadenopathy
> *   **P**rimary effusion lymphoma (associated with HHV-8)
> *   **B**urkitt & B-cell lymphomas (due to germinal center mutations & EBV)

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
