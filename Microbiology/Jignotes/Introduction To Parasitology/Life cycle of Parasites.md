---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Parasitology
up: 260
---

# Life cycle of Parasites

### Classification of Parasite Life Cycles

The [[Ascariasis#Life Cycle|life cycle]] of a parasite describes the developmental stages it undergoes to grow, reproduce, and transmit to new hosts. These cycles are broadly categorized into two main types based on the number of hosts required for their completion: the direct life cycle and the indirect life cycle.

> [!warning] Diagram Alert
> flowchart showing the difference between direct and indirect life cycle of parasites including definitive host and intermediate host distributions

#### 1. Direct Life Cycle (Simple Life Cycle)
When a parasite requires only one host (typically man) to complete its entire development and reproduction, it is referred to as having a direct life cycle or simple life cycle. There is no requirement for an intermediate host.

**Table: Parasites with a Direct Life Cycle**

| Parasite Group | Parasites Requiring Only One Host (Man) |
| :--- | :--- |
| **Protozoa** | *[[Entamoeba histolytica]]*<br>*[[Giardia lamblia]]*<br>*[[Trichomonas vaginalis]]*<br>*[[Balantidium coli]]*<br>*Cryptosporidium parvum*<br>*Cyclospora cayetanensis*<br>*Isospora belli*<br>*Microsporidia* |
| **Cestodes** | *[[Hymenolepis nana]]* |
| **Nematodes** | *[[Ascaris lumbricoides]]*<br>*[[Hookworm Infection\|Hookworm]]*<br>*Enterobius spp.*<br>*[[Trichuris trichiura]]*<br>*Strongyloides spp.* |

> **Mnemonic for Direct Life Cycle Nematodes:** 
> **HEATS** 
> **H** - *Hookworm* 
> **E** - *Enterobius spp.* 
> **A** - *Ascaris lumbricoides* 
> **T** - *Trichuris trichiura* 
> **S** - *Strongyloides spp.*

#### 2. Indirect Life Cycle (Complex Life Cycle)
When a parasite requires two or more hosts to complete its development, it possesses an indirect life cycle or complex life cycle. This typically involves one definitive host (where sexual reproduction occurs) and one or two intermediate hosts (where asexual multiplication or larval development occurs).

##### A. Indirect Life Cycle: One Definitive Host & One Intermediate Host
In these life cycles, the parasite needs exactly two hosts. Depending on the species, man can act as either the definitive host or the intermediate host.

**Table: Parasites Requiring Two Hosts**

| Parasite | Definitive Host | Intermediate Host |
| :--- | :--- | :--- |
| **Man acts as Definitive Host** | | |
| *Leishmania spp.* | Man | [[Leishmaniasis\|Sandfly]] |
| *[[Trypanosoma cruzi]]* | Man | [[Reduviid bugs]] |
| *[[Trypanosoma brucei]]* | Man | Tsetse fly |
| *[[Taenia solium]]* (causing [[intestinal taeniasis]]) | Man | Pig |
| *[[Taenia saginata]]* | Man | Cattle |
| *[[Hymenolepis diminuta]]* | Man | Rat flea |
| *Schistosoma spp.* | Man | Snail |
| *[[Trichinella spiralis]]* | Man | Pig |
| *Filarial worms* | Man | Mosquito (*Culex*, *Aedes*, *Anopheles*) and flies (*blackflies*, *deerflies*) |
| *[[Dracunculus medinensis]]* | Man | Cyclops |
| **Man acts as Intermediate Host** | | |
| *Plasmodium spp.* | Female *Anopheles mosquito* | Man |
| *Babesia spp.* | Tick | Man |
| *Sarcocystis lindemanni* | Cat and dog | Man |
| *[[Toxoplasma gondii]]* | Cat | Man |
| *[[Echinococcus granulosus]]* | Dog | Man |
| *Taenia solium* (causing [[Cysticercosis]]) | Man | Man |

##### B. Indirect Life Cycle: One Definitive Host & Two Intermediate Hosts
Some highly complex helminths require three distinct hosts to complete their biological life cycle: one definitive host and two successive intermediate hosts.

**Table: Parasites Requiring Three Hosts**

| Parasite | Definitive Host | First Intermediate Host | Second Intermediate Host |
| :--- | :--- | :--- | :--- |
| *Diphyllobothrium spp.* | Man | Cyclops | Fish |
| *[[Fasciola hepatica]]* | Man | Snail | Aquatic plant |
| *[[Fasciolopsis buski]]* | Man | Snail | Aquatic plant |
| *Paragonimus spp.* | Man | Snail | Crab and fish |
| *Clonorchis spp.* | Man | Snail | Fish |
| *Opisthorchis spp.* | Man | Snail | Fish |
| *Gnathostoma spinigerum* | Cat, dog, and man | Cyclops | Fish |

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
