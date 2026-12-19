---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 395
---

# Cellular Immunodeficiency

### Cellular Immunodeficiency Disorders

Cellular immunodeficiency refers to a group of primary immunodeficiency diseases primarily caused by defects in the development or function of [[T-lymphocytes]]. Because T-lymphocytes are the main effectors of [[Cell Mediated Immunity]], these disorders leave the host highly susceptible to [[AIDS#Opportunistic Infections|opportunistic infections]] caused by intracellular pathogens, including viruses, fungi, parasites, and certain bacteria.

> [!warning] Diagram Alert
> flowchart showing normal T-cell maturation in the thymus versus sites of genetic defects leading to cellular immunodeficiency

### Pathogen Susceptibility in T-Cell Defects

Patients with T-cell defects typically present with severe, recurrent, and often atypical infections. The specific types of pathogens that exploit cellular immunodeficiency differ significantly from those seen in B-cell (humoral) defects.

| Pathogen Category | Examples of Organisms | Clinical Features |
| :--- | :--- | :--- |
| **Viruses** | [[Cytomegalovirus#Cytomegalovirus\|Cytomegalovirus]] (CMV), [[Epstein-Barr virus]] (EBV), Enterovirus, [[Varicella-zoster virus]] | Severe, chronic, or disseminated viral infections; [[Rabies\|encephalitis]]. |
| **Fungi** | [[Candida albicans]], [[HIV  AIDS\|Pneumocystis jirovecii]], [[Cryptococcus neoformans]] | Persistent thrush, severe opportunistic [[pneumonia]], fungal meningitis. |
| **Parasites** | [[Giardia lamblia]], [[Toxoplasma gondii]], [[Cryptosporidium]] | Severe, chronic diarrhea; central nervous system toxoplasmosis. |
| **Intracellular Bacteria** | [[Mycobacterium tuberculosis]], [[Non-tuberculous mycobacteria]], [[Listeria monocytogenes]], [[Typhoid\|Salmonella]] | Aggressive and disseminated bacterial disease; failure to form granulomas. |

### Major Pure Cellular Immunodeficiencies

#### 1. DiGeorge Syndrome (Thymic Hypoplasia)
[[DiGeorge syndrome]] is the most prominent pure T-cell deficiency and is a classic example of a developmental anomaly affecting the immune system.

*   **Genetics:** Autosomal dominant disorder caused by a 22q11.2 microdeletion.
*   **Embryology:** Arises from the defective development of the 3rd and 4th pharyngeal pouches. 
*   **Pathogenesis:** Results in thymic aplasia or thymic hypoplasia, which directly halts T-cell maturation. Functioning [[B-lymphocytes]] may be normal, but lacking T-cell help, antibody responses to certain antigens may be impaired.
*   **Clinical Presentation:** Can be easily remembered using the classic mnemonic.

> **Mnemonic: CATCH 22**
> *   **C** - **Conotruncal cardiac defects** (e.g., Tetralogy of Fallot)
> *   **A** - **Abnormal facies** (narrow jaw, low-set ears, micrognathia)
> *   **T** - **Thymic aplasia** / Hypoplasia (leading to T-cell deficiency)
> *   **C** - **Cleft palate**
> *   **H** - **[[Hypocalcemia]]** (due to parathyroid hypoplasia, presenting with tetany)
> *   **22** - **Chromosome 22q11.2 deletion**

#### 2. Chronic Mucocutaneous Candidiasis
A highly specific T-cell defect where the immune system selectively fails to respond to a single fungal pathogen.

*   **Pathogenesis:** Impaired Cell Mediated Immunity specifically directed against *Candida albicans*. The exact genetic basis can vary, but it often involves defects in interleukin-17 (IL-17) signaling.
*   **Clinical Features:** Patients present with chronic, persistent, or recurrent superficial infections of the skin, mucous membranes, and [[Nail]] (non-invasive candidiasis). 
*   **Associations:** Often associated with endocrinopathies (e.g., [[hypoparathyroidism]], [[adrenocortical hypofunction - Addison's disease|Addison's disease]]) and other autoimmune disorders.
*   **Note:** Patients do *not* generally show increased susceptibility to other viruses or bacteria.

#### 3. Purine Nucleoside Phosphorylase (PNP) Deficiency
*   **Genetics:** A rare autosomal recessive disorder mapped to chromosome 14.
*   **Pathogenesis:** Caused by a deficiency of the enzyme purine nucleoside phosphorylase, which is essential for purine metabolism. This deficiency leads to an accumulation of toxic purine metabolites (e.g., deoxyguanosine triphosphate) that selectively destroy developing T-lymphocytes.
*   **Clinical Features:** Progressive decrease in T-cells leading to severe cellular immunodeficiency, recurrent infections, and frequently associated with neurological abnormalities.

### Combined Immunodeficiencies (T and B Cell Defects)
Because T-helper cells (CD4+) are essential for B-cell activation and antibody class switching, many severe T-cell defects inevitably present as [[combined immunodeficiencies]].

*   **Severe Combined Immunodeficiency (SCID):** The most profound immunodeficiency.
    *   *X-linked SCID:* Caused by a mutation in the IL2RG gene (common gamma chain of cytokine receptors). This is the most common form.
    *   *Autosomal Recessive SCID:* Most commonly caused by adenosine deaminase (ADA) deficiency (mutations in the ADA gene).
*   **Wiskott-Aldrich Syndrome:** An X-linked recessive disorder caused by a mutation in the WAS gene (leading to absence of WASP protein). It is characterized by the classic triad of [[Acute Eczematous Dermatitis|eczema]], [[Drug Induced Thrombocytopenia|thrombocytopenia]], and recurrent infections.
*   **Ataxia Telangiectasia:** An autosomal recessive disorder caused by a mutation in the ATM gene, resulting in a DNA repair defect. Presents with ataxia, spider angiomas (telangiectasia), and combined immune defects.
*   **Nezelof Syndrome:** A rare combined immunodeficiency characterized by functionally defective T-lymphocytes with normal or elevated but poorly functioning [[immunoglobulins]].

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
