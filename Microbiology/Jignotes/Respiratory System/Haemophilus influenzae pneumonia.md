---
status: pending
tags: []
subject: Microbiology
topic: Respiratory System
up: 544
---

### *Haemophilus influenzae* Pneumonia

**General Characteristics**
[[Haemophilus influenzae]] is a fastidious, obligate human parasite that normally colonizes the human upper respiratory tract. Members of this genus are pleomorphic Gram-negative coccobacilli that can range from small coccobacilli to long, slender filaments. 

| Feature | Description |
| :--- | :--- |
| **Gram Stain** | Gram-negative coccobacilli. |
| **Respiration** | Aerobic or facultative anaerobe. |
| **Motility** | Non-motile. |
| **Spore Formation** | Non-sporing. |
| **Key Growth Factors** | Requires X factor (hemin) and V factor (nicotinamide adenine dinucleotide or NAD). |
| **Culture Media** | Chocolate agar (supplies both factors). |

**Classification of Strains**
*   **Encapsulated (Typeable) Strains:** Possess a polysaccharide capsule and are divided into six serotypes (a through f). Haemophilus influenzae type b (Hib) has a capsule composed of polyribosylribitol phosphate and is classically associated with severe, invasive diseases like bacterial meningitis and epiglottitis in young children.
*   **Unencapsulated (Nontypeable) Strains:** Lack a capsule and are primarily responsible for mucosal infections. These strains are a significant cause of community-acquired pneumonia and bronchopneumonia, particularly among older adults and individuals with chronic lung disease.

**Virulence Factors**
*   **Capsular polysaccharide:** Present in typeable strains; highly antiphagocytic and facilitates hematogenous dissemination.
*   **IgA1 protease:** Cleaves secretory IgA on mucosal surfaces, facilitating the colonization of the respiratory tract mucosa.
*   **Pili / Fimbriae:** Mediate attachment to ciliated epithelial cells.
*   **Outer membrane proteins:** Contribute to host tissue adhesion and invasion.
*   **Lipooligosaccharide (LOS):** Endotoxin analog that induces airway inflammation and impairs ciliary clearance.

**Pathogenesis and Risk Factors**
*   **Transmission:** Spread occurs person-to-person via respiratory droplets.
*   **Mechanism:** Following inhalation and colonization of the [[nasopharynx]], unencapsulated strains typically undergo contiguous spread down the respiratory tract to cause bronchopneumonia. 
*   **Risk Factors:** Infection often occurs endogenously in patients with compromised local or systemic defenses. Major risk factors include advanced age, chronic obstructive pulmonary disease (COPD), [[emphysema]], smoking, and preceding viral infections (such as [[influenza virus]] infections, which damage the respiratory epithelium and inhibit ciliary action).

**Clinical Manifestations**
*   Patients typically present with symptoms of acute bacterial pneumonia (often lobar or bronchopneumonia pattern), including fever, chills, and purulent sputum production. 
*   It is also a major pathogen in acute exacerbations of chronic obstructive pulmonary disease.

**Laboratory Diagnosis**
*   **Specimen Collection:** Sputum, bronchoalveolar lavage, [[pleural fluid]], or [[blood]]. Clinical samples must not be refrigerated, as the organism is highly sensitive to cold temperatures.
*   **Microscopy:** Gram stain of sputum or body fluids reveals pleomorphic Gram-negative coccobacilli.
*   **Culture:**
    *   **Chocolate agar:** Blood is heated to lyse erythrocytes, releasing hemin and nicotinamide adenine dinucleotide, and simultaneously inactivating NAD-degrading enzymes. Colonies appear small, opaque, or iridescent.
    *   **Blood agar:** Fails to grow alone because the medium lacks accessible V factor.
    *   **Satellitism:** *H. influenzae* can grow on blood agar if cross-streaked with [[Staphylococcus aureus]]. The Staphylococci secrete V factor into the medium and their hemolysins release X factor from the red blood cells, allowing *H. influenzae* to form larger colonies immediately adjacent to the streak.
    *   > [!warning] Diagram Alert
> illustration of satellitism phenomenon showing haemophilus influenzae colonies growing adjacent to a staphylococcus aureus streak line on blood agar
*   **Antigen Detection:** For capsulated strains, the Quellung reaction (capsular swelling) can be observed when treated with type-specific antisera. Capsular antigen can also be detected via latex agglutination.

**Treatment and Prevention**

| Management | Clinical Details |
| :--- | :--- |
| **First-Line Antibiotics** | Severe or invasive infections are treated with third-generation cephalosporins such as cefotaxime or ceftriaxone. |
| **Alternative Therapies** | For non-life-threatening respiratory infections, amoxicillin-clavulanate, [[azithromycin]], or trimethoprim-sulfamethoxazole can be used. |
| **Drug Resistance** | Routine antibiotic sensitivity testing is required because many strains produce beta-lactamase, conferring resistance to [[ampicillin]] and penicillin. |
| **Prevention** | A conjugate vaccine against *H. influenzae* type b (Hib) is routinely administered to infants. While this dramatically lowered meningitis rates, it does not protect against the nontypeable strains that typically cause pneumonia. Prophylactic [[rifampin]] is administered to close contacts to eradicate carriage. |

**Mnemonics**
*   **Growth Requirements:** "**H**aemophilus **I**nfluenzae needs **H**emin (**X**) and **I**nfluences **NAD** (**V**)."
*   **Capnophilic Organisms (Require CO2):** **SHIN**
    *   **S**treptococcus pneumoniae
    *   **H**aemophilus influenzae
    *   **I** (Ignore)
    *   **N**eisseria species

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
