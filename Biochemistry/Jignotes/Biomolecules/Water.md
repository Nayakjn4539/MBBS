---
status: pending
tags: []
subject: Biochemistry
topic: Biomolecules
up: 8
---
# Water
Water is the most abundant substance in living systems, comprising 70% to 80% of the weight of most cells and more than 60% of human body weight. Its unique physical and chemical properties make it the ideal biologic solvent and shape the structure and function of all biomolecules.

#### Chemical Structure of Water
*   **Dipolar Nature:** The water molecule is an irregular, slightly skewed tetrahedron with oxygen at its center. 
*   **Bond Angle:** The angle between the two hydrogen atoms is 104.5° to 105°.
*   **Charge Distribution:** The strongly electronegative oxygen atom attracts electrons away from the hydrogen nuclei, leaving the hydrogens with a partial positive charge, while the oxygen's unshared electron pairs create a region of local negative charge.

> [!warning] Diagram Alert
> molecular structure of water showing the tetrahedral arrangement and partial positive and negative charges

#### Hydrogen Bonding
The dipolar nature of water allows it to form highly dynamic networks of hydrogen bonds. 
*   **Mechanism:** A hydrogen bond forms between the electronegative oxygen atom of one water molecule (hydrogen acceptor) and the partially positive hydrogen atom of an adjacent molecule (hydrogen donor).
*   **Strength:** Hydrogen bonds are fleeting, primarily electrostatic, and significantly weaker than covalent bonds (requiring about 5% of the energy needed to break a covalent O-H bond).
*   **Cohesiveness:** These interactions provide internal cohesion, giving water its liquid state at room temperature and making it highly structured.

### Water as the Universal Solvent

Water readily dissolves most biomolecules, which are typically charged or polar compounds (hydrophilic compounds). 

#### Dissolution of Polar Solutes
*   Water dissolves uncharged but polar molecules like sugars and alcohols by replacing solute-solute hydrogen bonds with water-solute hydrogen bonds.
*   Functional groups such as aldehydes, ketones, and amides provide lone pairs of electrons to serve as hydrogen acceptors.

#### Dissolution of Charged Solutes and Salts
*   **High Dielectric Constant:** Water effectively screens electrostatic interactions between dissolved ions due to its high dielectric constant (a measure of the number of dipoles in a solvent).
*   **Hydration Shells:** Water dissolves salts like NaCl by hydrating and stabilizing the Na+ and Cl- ions, neutralizing their charges and weakening their tendency to associate in a crystalline lattice.
*   **Entropy-Driven Process:** As salts dissolve, the ions acquire greater freedom of motion. The resulting increase in entropy (randomness) makes the dissolution process thermodynamically highly favorable.

### Interactions with Nonpolar and Amphipathic Molecules

#### Hydrophobic Interactions
*   Nonpolar molecules (hydrophobic compounds) like [[lipids]] and waxes are poorly soluble in water because they disrupt favorable water-water interactions without forming water-solute interactions.
*   Water forces these nonpolar molecules to cluster together in order to present the smallest hydrophobic area to the aqueous solvent, a phenomenon driven by the need to maximize thermodynamic stability and entropy.
*   This clustering effect—termed hydrophobic interactions—is a major determinant in the stabilization of protein structure and [[Cell Membrane|cell membranes]].

#### Amphipathic Molecules
*   Molecules that contain both polar (hydrophilic) and nonpolar (hydrophobic) regions are amphipathic molecules.
*   In an aqueous environment, these molecules spontaneously self-orient. The polar groups remain in contact with water, while the hydrophobic tails cluster away from water.
*   **Structural Formations:** This behavior drives the formation of micelles, [[liposomes]], and the lipid bilayer of biological membranes.

> [!warning] Diagram Alert
> cross section of a micelle and a lipid bilayer showing hydrophilic heads facing outward and hydrophobic tails sequestered inward

### Water as a Reactant

Water is not just a passive medium; it actively participates in vital [[Bordetella Pertussis#Biochemical Reactions|biochemical reactions]].

| Reaction Type | Description | Biological Example |
| :--- | :--- | :--- |
| **Hydrolysis** | Cleavage of bonds accompanied by the addition of the elements of water. Almost invariably exergonic. | Enzymatic depolymerization of [[Protein\|proteins]] and [[carbohydrates]]; cleavage of [[Adenosine Triphosphate\|ATP]] to [[Adenosine Diphosphate\|ADP]]. |
| **Condensation reactions** | Formation of a new bond with the elimination of the elements of water. Usually endergonic. | Formation of ATP from ADP and inorganic phosphate. |
| **Oxidation-reduction** | Water serves as an electron donor in specific reactions. | Splitting of water in photosynthesis to yield oxygen and electrons. |

### Biological Fitness and Physical Properties

The physical properties of water are essential for maintaining life and cellular Functional Organization Of The Human Body And Control Of Internal Environment.

*   **High Specific Heat:** Water requires substantial heat energy to raise its temperature. It acts as a "heat buffer" keeping an organism's temperature relatively constant amidst environmental fluctuations or metabolic heat production.
*   **High Heat of Vaporization:** Allows vertebrates to dissipate excess body heat efficiently by evaporating sweat.
*   **Density Anomaly:** Ice has a highly ordered, tetrahedral crystal structure that forces molecules further apart than in the liquid phase, making ice less dense than liquid water (0.92 g/ml vs 1.0 g/ml). Because ice floats, it insulates bodies of water, preventing them from freezing solid and preserving aquatic life.
*   **Internal Cohesion:** High cohesiveness facilitates processes like the transport of dissolved nutrients in plants via transpiration.

---
**Mnemonic to remember the properties of Water:**
**"SHAVE"**
*   **S**olvent (Universal solvent for polar/charged particles)
*   **H**eat capacity is high (Thermoregulation)
*   **A**mphipathic organizer (Drives micelle/bilayer formation)
*   **V**aporization heat is high (Effective cooling via sweat)
*   **E**xpands on freezing (Ice floats)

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
