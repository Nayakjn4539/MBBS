---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 503
---

# Antibodies

### Overview of Antibodies
Antibodies, also known as [[immunoglobulins]] (Ig), are specialized proteins that specifically bind with the antigenic determinant of an [[antigen]]. They are the primary mediators of [[humoral immunity]] and are produced by plasma cells, which are fully differentiated forms of [[B lymphocytes]]. The highly specific binding between an antigen and an immunoglobulin resembles a key fitting into a specific lock. Once bound, antibodies neutralize antigens directly and activate the [[complement system]] to facilitate the destruction of the invading organism.

### Structure of Antibodies
Most antibodies are large glycoproteins consisting of four polypeptide chains: two identical heavy (H) chains and two identical light (L) chains. 
*   **Chain Linkages:** These four chains are joined together by disulfide bridges, which permit molecular mobility. There are also intrachain disulfide bridges that stabilize individual segments.
*   **Hinge Region:** The heavy chains possess a flexible zone known as the hinge region, which allows the antibody arms to move and bind effectively to antigens.
*   **Structural Segments:** 
    *   **Heavy Chains:** Composed of a variable (V) segment (highly variable), a diversity (D) segment, a joining (J) segment (moderately variable), and a constant (C) segment. There are 9 major types of heavy chains in humans.
    *   **Light Chains:** Composed of V, J, and C segments (lacking the D segment). There are two primary types of light chains: *kappa* (κ) and *lambda* (λ).
*   **Functional Regions:**
    *   **Fab portion:** The V segments of both heavy and light chains combine to form the specific antigen-binding sites. 
    *   **Fc portion:** The constant region of the heavy chains forms the effector portion of the molecule, which dictates the downstream immune reactions (e.g., macrophage binding or complement activation).

> [!warning] Diagram Alert
> Labeled diagram of a typical Immunoglobulin G molecule, illustrating the Y-shaped structure with two heavy chains, two light chains, disulfide bridges, hinge region, and the Fab and Fc portions.

### Classes of Antibodies
There are five main classes of immunoglobulins based on the structure of their heavy chains: [[IgG]], [[IgA]], [[IgM]], [[IgD]], and [[IgE]]. 

> **Mnemonic for Antibody Classes:** 
> Remember the word **GAMED** to recall the five classes of immunoglobulins:
> **G** = IgG (Greatest amount in plasma, crosses placenta)
> **A** = IgA (Abundant in secretions)
> **M** = IgM (Massive, pentamer structure, first responder)
> **E** = IgE (Eosinophils and allergic reactions)
> **D** = IgD (Determines B cell activation)

**Characteristics of the Five Antibody Classes**
| Characteristic | IgG | IgA | IgM | IgD | IgE |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Structure** | Monomer | Monomer* | Pentamer | Monomer | Monomer |
| **Heavy Chain** | γ1, γ2, γ3, γ4 | α1, α2 | µ | δ | ε |
| **Additional Chains** | Nil | J chain, Secretory component (SC) | J chain | Nil | Nil |
| **Molecular Weight** | 150,000 | 160,000–385,000 | 900,000 | 180,000 | 190,000 |
| **Plasma Level (mg%)** | 1000 | 200 | 120 | 3 | 2 |
| **Half-Life (days)** | 21 | 6 | 5 | 3 | 2 |
| **Complement Activation**| Yes | Yes | Yes | No | No |
| **Placental Transfer** | Yes | No | No | No | No |
*\*Note: While listed generally as a monomer in plasma, IgA forms dimers and trimers in mucosal secretions.*

### Secretory Immunity (The Role of IgA)
IgA acts as the primary defense mechanism at mucosal surfaces (gastrointestinal, respiratory, genitourinary tracts). 
*   **Formation:** IgA units form dimers and trimers organized around a **J chain** and a polypeptide derived from epithelial cells called the secretory component (SC).
*   **Transport:** The secretory component acts as a receptor on the basal surface of epithelial cells, binding the IgA and allowing it to pass through the cell to be secreted via exocytosis into the luminal space.
*   **Infant Protection:** High levels of secretory IgA are passed to nursing infants through breast milk, conferring vital immune protection while the infant's own immune system remains immature.

### Genetic Basis of Antibody Diversity
The human immune system can produce an estimated 10^15 different immunoglobulin molecules to recognize a nearly infinite array of foreign antigens. This immense diversity is generated without prior exposure to the antigen through several genetic mechanisms during [[B cell development]]:
1.  **V(D)J Recombination:** One V segment, one D segment, and one J segment are randomly selected and recombined to form the variable portion of the heavy chain. A similar V and J recombination occurs in the light chains.
2.  **Junctional site diversity:** The segments join together in an imprecise and variable fashion.
3.  **Junctional insertion diversity:** Extra nucleotides are often randomly added at the junction sites.
4.  **Somatic mutation:** Further pinpoint mutations occur in the variable regions after B cell activation to increase binding affinity.

### Monoclonal Antibodies
A specific clone of [[B cells]] stimulated by a single antigen produces a singular, highly specific type of antibody, known as a monoclonal antibody. These have revolutionized modern therapeutics and diagnostics.
*   **Clinical Uses:**
    *   Measurement of specific drug or hormone levels in patient blood.
    *   Diagnosis of allergic diseases, hepatitis, and [[sexually transmitted diseases]].
    *   Early detection of [[Molecualr Basis of Cancer|cancer]].
    *   Preparation of specialized vaccines.
    *   Prevention of [[transplant rejection]].
    *   Targeted treatment of [[autoimmune diseases]].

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
