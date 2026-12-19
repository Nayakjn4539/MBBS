---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 524
---

# Intestinal Schistosomiasis

### Overview of Intestinal Schistosomiasis

Intestinal Schistosomiasis is a severe parasitic disease caused by several species of blood flukes belonging to the genus *Schistosoma*. Unlike most other trematodes, schistosomes are diecious (separate sexes), reside directly in the vascular system, and do not require a second intermediate host. The adult worms typically inhabit the rectal venous plexus and the portal venous plexus.

---

### Etiological Agents
Four main species of Schistosoma are responsible for Intestinal Schistosomiasis:

1.  **[[Schistosoma mansoni]]**: The most common cause, endemic in Africa, the Caribbean, South America, and the Arabian Peninsula. It resides primarily in the mesenteric veins draining the sigmoidorectal region.
2.  **[[Schistosoma japonicum]]**: Also known as the Oriental blood fluke, it is the most pathogenic species due to its high egg output (up to 3,000 eggs/day). It resides in the superior mesenteric vein.
3.  **Schistosoma intercalatum**: Found in Central and West Africa. 
4.  **Schistosoma mekongi**: Found in the Mekong River basin (Laos, Thailand, Cambodia).

**Mnemonic to remember the agents:**
> **M**any **J**apanese **I**ngest **M**eat 
> (**M**ansoni, **J**aponicum, **I**ntercalatum, **M**ekongi)

---

### Life Cycle and Transmission

> [!warning] Diagram Alert
> Flowchart detailing the life cycle of Schistosoma species from human host to freshwater snail and back to human via skin penetration

*   **Definitive Host**: Humans are the primary definitive host. Various animals like dogs, cats, cattle, and rodents can act as reservoir hosts (especially for *S. japonicum*).
*   **Intermediate Host**: Specific freshwater snails dictate the geographical distribution of each species.
*   **Infective Form**: The fork-tailed cercaria is the infective larval stage.
*   **Mode of Transmission**: Infection occurs when the free-living cercariae penetrate intact human skin during contact with contaminated water.

---

### Pathogenesis and Clinical Features

The pathogenesis of Intestinal Schistosomiasis is divided into three distinct stages, primarily driven by the host's immune response to the penetrating larvae and deposited eggs.

#### 1. Cercarial Dermatitis (Swimmer’s Itch)
*   Occurs 2-3 days after initial cercarial invasion.
*   Manifests as a severely itchy maculopapular rash at the site of penetration.
*   Particularly severe if humans are exposed to non-human (avian or mammalian) schistosomes, as the larvae die in the skin and provoke a severe localized allergic response.

#### 2. Katayama Fever (Acute Schistosomiasis)
*   Develops 3 to 8 weeks post-infection coinciding with the onset of egg-laying.
*   A serum sickness-like illness caused by the formation of immune complexes against egg antigens.
*   Clinical presentation includes high fever, generalized lymphadenopathy, [[Chronic Liver Disease|hepatosplenomegaly]], and profound peripheral blood eosinophilia.

#### 3. Chronic Schistosomiasis
Caused by eggs that become trapped in host tissues, evoking a strong cell-mediated granulomatous response.
*   **Intestinal Disease**: Egg deposition in the intestinal wall leads to mucosal hyperplasia, micro-abscesses, ulceration, and pseudopolyposis. Patients present with colicky abdominal pain, chronic diarrhea, and blood or mucus in stools (dysentery).
*   **Hepatosplenic Disease**: Eggs are swept via the portal circulation into the liver. Granulomas cause presinusoidal capillary blockade, ultimately resulting in Symmers' pipe stem fibrosis (thickened fibrotic bands around portal vessels). This leads to severe [[portal hypertension]], splenomegaly, and [[ascites]], though overall liver function often remains preserved.
*   **Ectopic Schistosomiasis**: Eggs may lodge in the lungs causing cor pulmonale, in the spinal cord causing myelopathy, or the kidneys causing [[nephrosclerosis]]. *S. japonicum* has a high predilection for causing central nervous system infection (brain lesions).
*   **Co-infections**: Chronic infection strongly predisposes individuals to secondary Salmonella infections due to bacterial colonization of the adult flukes.

---

### Comparison of Major Intestinal Schistosomes

| Feature | Schistosoma mansoni | Schistosoma japonicum |
| :--- | :--- | :--- |
| **Habitat** | Mesenteric veins of the sigmoidorectal region | Superior mesenteric vein |
| **Egg Morphology** | Non-operculated with a prominent **lateral spine** (110-175 µm) | Smaller, spherical with a **rudimentary lateral spine** |
| **Intermediate Host** | *Biomphalaria* species (snail) | *Oncomelania* species (snail) |
| **Zoonotic Reservoir** | Monkeys, rodents (less common) | Dogs, cats, pigs, cattle, water buffalo (major reservoirs) |
| **Pathogenicity** | Moderate | Most pathogenic (produces up to 3000 eggs/day) |

---

### Laboratory Diagnosis

> [!warning] Diagram Alert
> Microscopic images distinguishing the lateral spined egg of S. mansoni and the small spherical egg of S. japonicum

*   **Stool Microscopy**: Definitive diagnosis relies on demonstrating the characteristic non-operculated eggs in feces. Sedimentation techniques (gravity or centrifugal) are utilized to concentrate the eggs.
*   **Hatching Test**: Stool is diluted in water and a perpendicular beam of light is used to stimulate the hatching of motile miracidia, which are observed swimming towards the light.
*   **Rectal Biopsy**: Highly sensitive. Demonstrates egg granulomas in the rectal mucosa. The egg shell of *S. mansoni* is acid-fast and can be visualized using a modified Ziehl-Neelsen stain.
*   **[[Streptococcus pyogenes#Antigen Detection|Antigen Detection]]**: Detection of circulating cathodic antigen (CCA) in urine and circulating anodic antigen (CAA) or soluble egg antigen (SEA) in serum.
*   **Antibody Detection**: Assays such as [[Enzyme-Linked Immunosorbent Assay|ELISA]] and EITB (Enzyme-linked Immunoelectrotransfer Blot) detect serum antibodies. Useful for early disease or light infections, though they cannot easily differentiate active from past infections.

---

### Treatment and Prevention

*   **Pharmacotherapy**: 
    *   **[[Praziquantel]]** is the drug of choice for all species causing Intestinal Schistosomiasis.
    *   **Oxamniquine** is a highly effective alternative specifically for *S. mansoni* infections.
*   **Prevention Strategies**: Include sanitary disposal of human feces, control of intermediate snail hosts using molluscicides, targeted mass drug administration, and extensive health education to avoid contact with infested water.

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
