---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 153
---

# Type II Hypersensitivity

## Definition
Type II Hypersensitivity (also known as cytotoxic or cytolytic hypersensitivity) is an immune-mediated disorder caused by the binding of [[IgG]] or [[IgM]] antibodies to target antigens present on the surface of specific cells or fixed within extracellular tissues (e.g., basement membranes). 

## Antigens Involved
The target antigens that elicit this humoral response can be:
*   **Intrinsic (Endogenous) Antigens**: Normal or altered cell surface molecules and extracellular matrix components.
*   **Exogenous Antigens**: Foreign substances (such as a drug metabolite) that become absorbed onto the host cell surface.

## Pathogenesis and Mechanisms of Tissue Injury
The reaction generally appears within 15–30 minutes of antigen exposure, although certain conditions like [[Myasthenia gravis]] or [[Thyroiditis]] take longer to clinically manifest. The binding of the antibodies triggers disease through three principal mechanisms:

### 1. Opsonization and Phagocytosis
When circulating cells (e.g., erythrocytes or platelets) are targeted by antibodies:
*   **Opsonization**: The target cells are coated with IgG or IgM antibodies and the complement breakdown product C3b.
*   **Phagocytosis**: Phagocytes (specifically [[macrophages]] and [[Leukocyte Classification#Neutrophils|neutrophils]]) possess receptors for the Fc fragment of IgG and for C3b. They avidly bind to the opsonized cells and destroy them.
*   **Site of Destruction**: The phagocytosis and clearance of these antibody-coated cells usually occur in the spleen, leading to circulating cell depletion.
*   *Clinical Examples*: [[Auto-immune hemolytic anemia|Autoimmune hemolytic anemia]], Transfusion reactions, Hemolytic disease of newborn (Rh incompatibility), and [[Immune Thrombocytopenic Purpura]].

### 2. Complement- and Fc Receptor-Mediated Inflammation
When antibodies bind to fixed tissues or extracellular matrix antigens (e.g., glomerular basement membranes):
*   **Complement Activation**: The bound antigen-antibody complexes activate the classical pathway of the [[complement system]].
*   **Chemotaxis**: This generates the anaphylatoxins C3a and C5a, which act as potent chemotactic factors to recruit and activate neutrophils and [[monocytes]].
*   **Tissue Damage**: The recruited leukocytes bind to the antibodies via their Fc receptors, become activated, and release [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]] and [[reactive oxygen species]] (ROS), causing severe localized tissue injury and inflammation.
*   *Clinical Examples*: [[Goodpasture syndrome]], [[Acute rheumatic fever]].

### 3. Antibody-Mediated Cellular Dysfunction
In some conditions, antibodies directed against specific cell surface receptors impair or alter cellular function *without* causing cell death or provoking an inflammatory response:
*   **Receptor Inhibition**: Antibodies may block normal receptor-ligand interactions. For example, in Myasthenia gravis, antibodies against the acetylcholine receptor block neuromuscular transmission at the motor end plates, leading to muscle weakness.
*   **Receptor Stimulation**: Antibodies may mimic the physiologic ligand and inappropriately stimulate the receptor. For example, in [[Graves Disease|Graves disease]], antibodies against the TSH receptor stimulate thyroid epithelial cells, causing hyperthyroidism.
*   **Intercellular Junction Disruption**: Antibodies against structural proteins can disrupt tissue integrity. For example, in [[Pemphigus vulgaris]], antibodies against desmosomes disrupt intercellular junctions, resulting in the formation of vesicles and bullae.

> [!warning] Diagram Alert
> flowchart showing the three main mechanisms of Type II hypersensitivity: Opsonization/Phagocytosis, Inflammation, and Antibody-Mediated Cellular Dysfunction

## Important Clinical Examples

| Disease | Target Antigen | Mechanism of Injury |
| :--- | :--- | :--- |
| **Autoimmune hemolytic anemia** | Erythrocyte surface antigens | Opsonization and phagocytosis |
| **Goodpasture syndrome** | Noncollagenous protein in basement membranes (kidney and lung) | Complement- and Fc receptor-mediated inflammation |
| **Myasthenia gravis** | Acetylcholine receptor | Antibody-mediated cellular dysfunction (inhibition) |
| **Graves disease** | TSH receptor | Antibody-mediated cellular dysfunction (stimulation) |
| **Pemphigus vulgaris** | Proteins in intercellular junctions of epidermal cells (desmosomes) | Antibody-mediated cellular dysfunction (disruption of intercellular adhesions) |
| **Acute rheumatic fever** | Streptococcal cell wall antigen (antibodies cross-react with myocardial antigen) | Inflammation and macrophage activation |
| **[[Pernicious anemia]]** | Intrinsic factor of gastric parietal cells | Neutralization of intrinsic factor, decreased absorption of [[Vitamin B12\|vitamin B12]] |

## Mnemonic 
To easily remember the common examples of Type II Hypersensitivity:
**My Blood Group Is Rh Positive**

*   **My**: Myasthenia gravis 
*   **Blood**: Blood transfusion reaction 
*   **Group**: Graves disease, Goodpasture syndrome 
*   **Is**: Immune Thrombocytopenic Purpura (ITP), Immune hemolytic anemia 
*   **Rh**: Rh incompatibility (Hemolytic disease of the newborn), [[Rheumatic fever]] 
*   **Positive**: Pernicious anemia, Pemphigus vulgaris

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
