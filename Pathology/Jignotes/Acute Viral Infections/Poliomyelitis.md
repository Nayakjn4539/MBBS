---
status: pending
tags: []
subject: Pathology
topic: Acute Viral Infections
up: 263
---

# Poliomyelitis

**Poliomyelitis** (commonly known as polio) is an acute systemic viral infection caused by the [[poliovirus]], leading to a wide range of manifestations, from mild, self-limited infections to the devastating paralysis of limb and respiratory muscles.

#### Etiology and Virology
*   **Causative Agent:** Poliovirus
*   **Family & Genus:** Member of the *Picornaviridae* family, specifically the enterovirus genus.
*   **Structure:** Spherical, unencapsulated single-stranded RNA virus.
*   **Serotypes:** There are three major strains (Types 1, 2, and 3). Poliovirus type 1 is the most common cause of epidemics and paralytic disease.
*   **Host:** Infects only humans.

#### Transmission
*   **Route:** Predominantly transmitted via the fecal-oral route. 
*   **Entry:** The virus is ingested, primarily infecting the [[oropharynx]] and the [[intestinal mucosa]].

#### Pathogenesis
The mechanism by which the poliovirus enters the host and causes systemic and neurological disease follows a specific sequence of events:

> [!warning] Diagram Alert
> flowchart showing the sequence of poliovirus infection from ingestion to central nervous system invasion

1.  **Viral Entry and Binding:** The virus is ingested and infects human cells by binding to the specific cellular receptor CD155, which is expressed on [[Simple diffusion|epithelial cells]], [[lymphocytes]], and neurons.
2.  **Primary Replication:** Initial viral replication occurs in the mucosa of the [[pharynx]] (tonsils) and the gut, specifically within the Peyer patches of the ileum.
3.  **Lymphatic Spread:** The virus is secreted into saliva and swallowed, multiplying further and spreading through lymphatics to regional lymph nodes.
4.  **Viremia:** From the [[lymph nodes]], the virus enters the bloodstream, producing a transient viremia and fever.
5.  **CNS Invasion:** In approximately 1% of infected individuals, the virus secondarily invades the [[central nervous system]] (CNS). Spread to the CNS occurs either by crossing the Blood-Brain Barrier or via retrograde transport along the axons of motor neurons.
6.  **Neuronal Destruction:** The virus actively replicates in and destroys the motor neurons of the anterior horn of the spinal cord and the brainstem, leading to flaccid paralysis.

#### Clinical Manifestations
The clinical spectrum of poliovirus infection is highly variable:
*   **Asymptomatic Infection:** The vast majority of poliovirus infections are completely asymptomatic.
*   **Abortive Poliomyelitis:** In non-immunized patients, it causes a subclinical or mild gastroenteritis, presenting with non-specific symptoms like fever, fatigue, and sore throat.
*   **Non-paralytic Poliomyelitis (Aseptic Meningitis):** Features of meningeal irritation causing aseptic meningitis. Patients present with stiffness of the neck and back, along with fever.
*   **Paralytic Poliomyelitis (1% of cases):**
    *   **Spinal Poliomyelitis:** Destruction of motor neurons in the spinal cord resulting in asymmetric flaccid paralysis of the limbs.
    *   **Bulbar Poliomyelitis:** Involvement of the brainstem causing paralysis of respiratory muscles and cranial nerves, which can be rapidly fatal.

> **Mnemonic for Poliomyelitis Pathogenesis & Features: POLIO**
> **P** - **P**eyer's patches (primary site of gut replication)
> **O** - **O**ral-fecal transmission
> **L** - **L**ower motor neuron lesion (flaccid paralysis, anterior horn cell destruction)
> **I** - **I**mmunization prevents disease (Salk/Sabin)
> **O** - **O**ropharynx initial entry

#### Morphologic and Histopathologic Features
Pathological changes are most pronounced in the central nervous system, specifically targeting the grey matter (polio) of the spinal cord (myelitis).

*   **Gross Pathology:**
    *   Swelling and congestion of the spinal cord and brainstem.
    *   In fatal cases, tissue destruction is seen in the cerebral ganglia, reticular formation, cerebellar nuclei, Adrenal Gland, [[thalamus]], and cerebral cortex.
*   **Microscopic Pathology:**
    *   **Hallmark Feature:** Mononuclear perivascular cuffs (lymphocytes and macrophages) surrounding the anterior horn motor neurons of the spinal cord.
    *   **Neuronal Injury:** Infected neurons undergo degeneration, necrosis, and subsequent neuronophagia (phagocytosis of necrotic neuronal debris by microglia and [[macrophages]]).
    *   **Late Stage:** Healing leads to gliosis and loss of anterior horn cells, explaining the permanent motor deficit and subsequent [[Remodeling of Muscle#Muscle Atrophy|muscle atrophy]].

#### Laboratory Diagnosis
Early and accurate diagnosis is critical for epidemiological tracking and patient management.

| Diagnostic Method | Description |
| :--- | :--- |
| **Viral Culture** | Isolation of the virus from stool samples (most common and reliable) or throat secretions. |
| **Molecular Testing** | Detection of viral RNA in throat secretions, [[cerebrospinal fluid]], or stool using [[Recombinant DNA technology and polymerase chain reaction\|Polymerase Chain Reaction]] (PCR). |
| **Serology** | Demonstration of a fourfold rise in specific neutralizing [[antibodies]] between acute and convalescent phase sera. |
| **CSF Examination** | Shows findings consistent with aseptic meningitis: clear or slightly turbid fluid, normal or slightly raised CSF protein, normal CSF sugar, and pleocytosis (initially [[Leukocyte Classification#Neutrophils\|neutrophils]], rapidly shifting to lymphocytes). |

#### Prevention and Vaccination
Because poliovirus infects only humans and shows limited genetic variation, immunization programs have been highly successful in nearly eradicating the disease globally.

*   **Inactivated Polio Vaccine (Salk Vaccine):** An injected formulation containing killed virus. Protects against all three serotypes and prevents systemic viremia, though it provides less mucosal immunity.
*   **Oral Polio Vaccine (Sabin Vaccine):** An attenuated live virus formulation administered orally. Mimics natural infection, providing excellent mucosal immunity (IgA) in the gut. 
    * *Note on Vaccine Complications:* Rare cases of poliomyelitis occurring post-vaccination are due to mutations in the attenuated vaccine strain reverting to wild-type, virulent forms.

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
