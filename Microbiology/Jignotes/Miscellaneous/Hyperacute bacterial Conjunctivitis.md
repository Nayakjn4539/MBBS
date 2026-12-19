---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 607
---

# Hyperacute bacterial Conjunctivitis

### Bacterial Conjunctivitis

#### Overview & Clinical Presentation

`Bacterial conjunctivitis` (commonly referred to as "pink eye") is an inflammatory condition of the conjunctiva marked by the presence of a `purulent discharge (pus) or watery discharge, along with crusting on the eyelashes. While frequently treated with empirical antibiotics, only a minority of total conjunctivitis cases are actually caused by bacterial infections. Severe, hyperacute, and purulent forms of the disease require prompt identification and targeted antimicrobial therapy to prevent destructive complications such as permanent scarring of the [[cornea]] or `conjunctiva.

> [!warning] Diagram Alert
> Flowchart detailing the clinical algorithm for a patient presenting with purulent eye discharge, differentiating between gonococcal, chlamydial, and other bacterial etiologies based on microscopy and culture results

#### Major Causative Agents

Several bacterial pathogens are responsible for acute and highly contagious forms of conjunctivitis.

| Bacterial Pathogen                              | Associated Clinical Syndrome                                                     | Key Characteristics                                                                                                                                                             |
| :---------------------------------------------- | :------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| _[[Neisseria gonorrhoeae]]_                     | [[Ophthalmia neonatorum]] (newborns); Acute purulent conjunctivitis              | Manifests as a severe, hyperacute purulent infection; intracellular `gram-negative diplococci.                                                                                  |
| _Haemophilus influenzae biotype aegyptius_      | `Purulent contagious conjunctivitis (Egyptian ophthalmia)                        | Formerly known as `Koch-Weeks bacillus; causes a highly contagious form of "pink eye" and is associated with `Brazilian purpuric fever.                                         |
| _[[Chlamydia trachomatis]]_ (Serotypes D-K)     | [[Chlamydial Conjunctivitis#Inclusion Conjunctivitis\|Inclusion conjunctivitis]] | Affects newborns and adults; characterized by an acute, purulent presentation with [[Pathogenesis of Viral Infections#Inclusion Bodies\|inclusion bodies]] in epithelial cells. |
| _Chlamydia trachomatis_ (Serotypes A, B, Ba, C) | [[Trachoma]]                                                                     | A chronic keratoconjunctivitis that involves persistent inflammation and scarring, frequently leading to blindness.                                                             |

_Other organisms implicated in bacterial eye infections include_ _[[Pseudomonas aeruginosa]]_, _[[Streptococcus pyogenes]]_, _[[Treponema pallidum]]_, _and_ _[[Mycobacterium tuberculosis]]_.

#### Neonatal Manifestations (Ophthalmia Neonatorum)

`Ophthalmia neonatorum` is a severe neonatal conjunctivitis contracted during the infant's passage through an infected birth canal.

- **Gonococcal Ophthalmia Neonatorum:** Caused by _Neisseria gonorrhoeae_, presenting with a profuse, hyperacute `purulent exudate.
- **Chlamydial Ophthalmia Neonatorum:** Caused by _Chlamydia trachomatis_ (serotypes D-K). Over 50 percent of infants born to infected mothers will contract a symptomatic infection. If left untreated, it leads to permanent scarring of the eye structures.

#### Laboratory Diagnosis

Definitive microbiological diagnosis is essential for hyperacute and purulent presentations to guide appropriate therapy.

- **Specimen Collection:**
  - `Conjunctival swabs or scrapings are obtained directly from the eye.
  - Swabs from the lower conjunctiva are ideal for `ophthalmia neonatorum`, whereas upper conjunctiva swabs are preferred for `trachoma`.
- **Microscopy:**
  - **Gram Stain:** Essential for the rapid presumptive diagnosis of _Neisseria gonorrhoeae_. A positive smear reveals kidney bean-shaped `gram-negative diplococci` residing intracellularly within `polymorphonuclear leukocytes.
  - **Giemsa/Iodine Staining:** Used to visualize the characteristic intracellular `inclusion bodies` of _Chlamydia trachomatis_ inside infected conjunctival epithelial cells.
- **Culture Methods:**
  - _Neisseria gonorrhoeae_: Requires selective media such as `Thayer-Martin medium, `Modified Thayer-Martin medium, or `New York City medium incubated at 35°C to 36°C under 5-10% CO₂.
  - _Haemophilus influenzae biotype aegyptius_: Cultured on `Chocolate agar because it is a fastidious organism requiring exogenous X factor (`hemin) and V factor (`nicotinamide adenine dinucleotide) released from lysed red blood cells.

#### Management and Treatment

- **Gonococcal Infections:** Hyperacute conjunctivitis caused by _Neisseria gonorrhoeae_ is a medical emergency. [[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]] is commonly used to prevent destructive complications.
- **Chlamydial Infections:** `Inclusion conjunctivitis` and associated infant pneumonia are effectively treated with [[Erythromycin]].
- **Haemophilus Infections:** Appropriate antibiotic eye drops or systemic antibiotics are utilized to treat _Haemophilus aegyptius_ to shorten the duration of the purulent discharge.

**Mnemonic to Remember Highly Contagious/Purulent Bacterial Conjunctivitis Agents:**
**"CHaN"**

- **C** - _Chlamydia trachomatis_ (`Inclusion conjunctivitis`)
- **Ha** - _Haemophilus aegyptius_ (`Purulent contagious conjunctivitis`)
- **N** - _Neisseria gonorrhoeae_ (`Ophthalmia neonatorum`)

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
