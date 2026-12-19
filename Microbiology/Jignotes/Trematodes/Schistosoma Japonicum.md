---
status: pending
tags: []
subject: Microbiology
topic: Trematodes
up: 299
---

# Schistosoma Japonicum

**Epidemiology and General Features**
*   Commonly known as the **Oriental blood fluke**.
*   It is the most pathogenic species among the **schistosomes** and is highly zoonotic.
*   **Geographical Distribution**: Far East (China, Japan, Philippines, Indonesia). *Not reported in India.* 
*   **Target Age Group**: Most commonly affects children aged 5–10 years.

**Habitat and Hosts**
| Feature | Description |
| :--- | :--- |
| **[[Life cycle of Parasites\|Definitive Host]]** | Man, dog, cat, and rodents (highly zoonotic) |
| **Intermediate Host** | Freshwater snails of the genus ***Oncomelania*** |
| **Habitat in Humans** | Adult worms reside in the **mesenteric veins** draining the ileocecal region (colon) |
| **Infective Form** | Fork-tailed **cercariae** |
| **Mode of Transmission** | Skin penetration by free-swimming **cercariae** in contaminated freshwater |

**Morphology**
*   **Adult Worms**: The body surface (tegument) is *smooth*, which distinguishes it from other major schistosomes (*[[Schistosoma mansoni]]* and *[[Schistosoma haematobium]]*, which have tuberculated/rough teguments).
*   **Eggs**: 
    *   Relatively smaller (70–100 µm × 50–70 µm) and more spherical than other schistosomes.
    *   Possess a characteristic **rudimentary lateral spine** (or knob), which may be absent in some strains.
    *   Excreted primarily in feces.

> [!warning] Diagram Alert
> line drawing of Schistosoma japonicum egg highlighting its spherical shape and the rudimentary lateral spine

**Pathogenesis and Clinical Features**
*Schistosoma japonicum* causes a severe form of **[[schistosomiasis]]** with manifestations classified into distinct stages:
*   **Cercarial Dermatitis (Swimmer's Itch)**: An itchy, maculopapular rash developing 2-3 days after cercarial penetration into the skin.
*   **Katayama Fever (Acute Schistosomiasis)**: Seen after about 40 days. An immune complex-mediated serum sickness-like illness. It is severe and sometimes fatal.
*   **Intestinal Disease**: Deposition of egg granulomas in the intestinal wall leads to mucosal hyperplasia, ulcers, microabscesses, pseudopolyposis, and substantial blood loss.
*   **Hepatosplenic Disease**: Vigorous granulomatous response surrounding the eggs in the liver causes severe periportal fibrosis and **[[portal hypertension]]**.
*   **Central Nervous System (CNS) Infection**: Occurs in 2–4% of cases. The **parietal lobe** is the most common site of involvement, presenting with Jacksonian convulsions and grand mal **[[seizures]]**.
*   **Malignancy**: Chronic infection is strongly associated with **[[colorectal carcinoma]]** and **liver carcinoma** (along with cirrhosis).
*   **Co-infections**: Chronic infection frequently predisposes patients to secondary infections with ***[[Enteric Fever|Salmonella]]* species** and **Hepatitis B virus**.

**Laboratory Diagnosis**
*   **Stool Microscopy**: The primary diagnostic method. Saline wet mounts and concentration techniques (like sedimentation) are used to detect the characteristic spherical eggs with a rudimentary lateral spine in the feces.
*   **Serology**: **[[Enzyme-linked immunosorbent assay]]** (ELISA) and **Western blot** techniques can be used to detect parasite-specific antibodies or circulating antigens.
*   **Imaging Methods**: Ultrasonography, CT, and MRI are used to detect hepatosplenic complications or CNS lesions.

**Treatment**
*   **Drug of Choice**: **[[Praziquantel]]** (Given at a higher dose for Asian schistosomes: 20 mg/kg, three doses in 1 day).

**Mnemonic**
To remember the key features of *Schistosoma japonicum*, remember **JAPAN**:
*   **J** – **Japonicum** (Species name)
*   **A** – **Animals** (Highly zoonotic; infects dogs, cats, rodents)
*   **P** – **Parietal lobe** (Most common CNS site for seizures)
*   **A** – **Abdominal veins** (Resides in mesenteric veins of ileocecal region)
*   **N** – **No big spine** (Has only a small, rudimentary lateral spine)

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
