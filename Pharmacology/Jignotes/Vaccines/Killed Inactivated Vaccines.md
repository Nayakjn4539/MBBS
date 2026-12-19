---
status: pending
tags: []
subject: Pharmacology
topic: Vaccines
up: 1391
---

# Killed Inactivated Vaccines

Killed inactivated vaccines consist of whole microorganisms (bacteria or viruses) that have been killed or inactivated through the use of heat or chemicals (such as formaldehyde). Because the pathogens are completely dead, they are incapable of replicating or causing disease in the host, making them a safe option for immunization.

> [!warning] Diagram Alert
> flowchart comparing the mechanism of immune response generation between live attenuated vaccines and killed inactivated vaccines

#### Characteristics of Killed Inactivated Vaccines
*   **Safety Profile**: Extremely safe, as there is zero risk of the pathogen reverting to a virulent form and causing the disease.
*   **Type of Immunity**: They primarily stimulate [[humoral immunity]] (the production of circulating antibodies like [[IgG]]), but lack a strong [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]] or local [[IgA]] response.
*   **Dosage & Boosters**: Because they do not replicate in the host, the antigenic mass is limited to the exact dose injected. Thus, they typically induce a weaker immune response and require multiple primary doses and subsequent booster doses to maintain protective antibody levels.
*   **Adjuvants**: They frequently require the addition of [[adjuvants]] (e.g., aluminum salts) to enhance their immunogenicity.
*   **Stability**: They are relatively stable, possess a longer shelf life, and are less dependent on a strict cold chain compared to [[live attenuated vaccines]].

#### Indications in Special Populations
*   **Immunocompromised patients**: Safe to administer, as there is no risk of the vaccine causing an opportunistic infection.
*   **Pregnancy**: Generally safe and have no absolute contraindications, unlike live vaccines which are avoided.

#### Examples of Killed Inactivated Vaccines

**Viral Vaccines**
*   [[Rabies vaccine]] 
*   Polio vaccine (Salk vaccine / Inactivated poliovirus vaccine)
*   [[Hepatitis A vaccine]]
*   [[Japanese encephalitis b vaccine#Japanese Encephalitis Vaccine|Japanese encephalitis vaccine]]
*   [[Influenza vaccine]] (injectable form)
*   Kyasanur Forest Disease vaccine (KFD)

**Bacterial Vaccines**
*   Cholera vaccine (inactivated oral or injectable)
*   [[Typhoid vaccine]] (injectable)
*   Pertussis vaccine (whole-cell or acellular)
*   Plague vaccine

> **Mnemonic for Killed Viral Vaccines: "RIP Always"**
> *   **R** = Rabies vaccine
> *   **I** = Influenza vaccine (injectable)
> *   **P** = Polio vaccine (Salk/IPV)
> *   **A** = Hepatitis A vaccine

> **Mnemonic for Killed Bacterial Vaccines: "Please Protect The Cholera"**
> *   **P** = Plague vaccine
> *   **P** = Pertussis vaccine
> *   **T** = Typhoid vaccine
> *   **C** = Cholera vaccine

#### Comparison: Killed Vaccines vs. Live Attenuated Vaccines

| Feature | Killed Inactivated Vaccines | Live Attenuated Vaccines |
| :--- | :--- | :--- |
| **Pathogen State** | Killed via heat or chemicals | Weakened but alive |
| **Safety / Reversion** | Safe; no reversion to virulence | May rarely revert to virulence |
| **Immunity Type** | Mostly humoral immunity (IgG); systemic only | Both humoral immunity and cell-mediated immunity; systemic and local |
| **Duration of Immunity** | Shorter; requires booster doses | Longer lasting; often a single dose is sufficient |
| **Need for Adjuvants** | Yes | No |
| **Doses Required** | Multiple (primary series + boosters) | Usually single dose |
| **Stability** | Highly stable; less dependent on cold chain | Less stable; strict cold chain required |
| **Contraindications** | Safe in pregnancy and [[Acquired Immunodeficiency Syndrome\|immunodeficiency]] | Contraindicated in pregnancy and immunodeficiency |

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
