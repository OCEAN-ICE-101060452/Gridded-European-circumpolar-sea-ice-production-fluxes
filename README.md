<!-----

You have some errors, warnings, or alerts. If you are using reckless mode, turn it off to see inline alerts.
* ERRORs: 0
* WARNINGs: 0
* ALERTS: 6

Conversion time: 2.337 seconds.


Using this Markdown file:

1. Paste this output into your source file.
2. See the notes and action items below regarding this conversion run.
3. Check the rendered output (headings, lists, code blocks, tables) for proper
   formatting and use a linkchecker before you publish this page.

Conversion notes:

* Docs to Markdown version 1.0β36
* Fri Jun 14 2024 00:35:48 GMT-0700 (PDT)
* Source doc: OCEAN-ICE-Deliverable-D1.4
* Tables are currently converted to HTML tables.
* This document has images: check for >>>>>  gd2md-html alert:  inline image link in generated source and store images to your server. NOTE: Images in exported zip file from Google Docs may not appear in  the same order as they do in your doc. Please check the images!


WARNING:
You have 4 H1 headings. You may want to use the "H1 -> H2" option to demote all headings by one level.

----->


<p style="color: red; font-weight: bold">>>>>>  gd2md-html alert:  ERRORs: 0; WARNINGs: 1; ALERTS: 6.</p>
<ul style="color: red; font-weight: bold"><li>See top comment block for details on ERRORs and WARNINGs. <li>In the converted Markdown or HTML, search for inline alerts that start with >>>>>  gd2md-html alert:  for specific instances that need correction.</ul>

<p style="color: red; font-weight: bold">Links to alert messages:</p><a href="#gdcalert1">alert1</a>
<a href="#gdcalert2">alert2</a>
<a href="#gdcalert3">alert3</a>
<a href="#gdcalert4">alert4</a>
<a href="#gdcalert5">alert5</a>
<a href="#gdcalert6">alert6</a>

<p style="color: red; font-weight: bold">>>>>> PLEASE check and correct alert issues and delete this message and the inline alerts.<hr></p>


**Ocean Cryosphere** **Exchanges in Antarctica: **

**Impacts on Climate and the Earth system**

Gridded European circumpolar sea ice production fluxes

Deliverable D1.4



<p id="gdcalert1" ><span style="color: red; font-weight: bold">>>>>>  gd2md-html alert: inline image link here (to images/image1.png). Store image on your image server and adjust path/filename/extension if necessary. </span><br>(<a href="#">Back to top</a>)(<a href="#gdcalert2">Next alert</a>)<br><span style="color: red; font-weight: bold">>>>>> </span></p>


![alt_text](images/image1.png "image_tooltip")



<table>
  <tr>
   <td>

<p id="gdcalert2" ><span style="color: red; font-weight: bold">>>>>>  gd2md-html alert: inline image link here (to images/image2.jpg). Store image on your image server and adjust path/filename/extension if necessary. </span><br>(<a href="#">Back to top</a>)(<a href="#gdcalert3">Next alert</a>)<br><span style="color: red; font-weight: bold">>>>>> </span></p>


<img src="images/image2.jpg" width="" alt="alt_text" title="image_tooltip">

   </td>
   <td>OCEAN:ICE is co-funded by the European Union, Horizon Europe Funding Programme for research and innovation under grant agreement Nr. 101060452 and by UK Research and Innovation
<p>
<a href="https://ocean-ice.eu/">https://ocean-ice.eu/</a>
   </td>
  </tr>
</table>


**About this document**

**Deliverable: **D1.4 Gridded European circumpolar sea ice production fluxes

**Work Package:** WP1 Subpolar circulation, heat delivery and water mass Export

**Delivery date: **July 2024 (month 21)

**Type of document:** Report 

**Dissemination level:** Public 

**Lead beneficiary and author:** PP3_ Alfred-Wegener-Institut Helmholtz-Zentrum Für Polar- Und Meeresforschung (AWI), Markus Janout

**Contributors (Researchers involved in the deliverable)**: 

PP3 - Alfred-Wegener-Institut Helmholtz-Zentrum Für Polar- Und Meeresforschung (AWI):  \
Lars Kaleschke, Andreas Preußer, Christian Haas

**Cover sheet:** Mean sea ice production flux [m/year] over the period 1992-2023 derived from SSM/I sea ice concentration and ERA5 reanalysis. Credit: Lars Kaleschke / AWI Bremerhaven, July 2024.



**Table of contents**


[TOC]



# 1.Publishable summary

This deliverable is a new dataset of sea ice production (SIP) in Antarctic coastal polynyas, critical regions for sea ice formation and dense water formation. Using Earth Observation data and atmospheric reanalysis, we use a heat budget method to estimate the SIP. We use sea ice concentration (SIC) from passive microwave sensors and ECMWF ERA5 reanalysis for near-surface wind speed and surface air temperature. Comparison against previous literature shows broad consistency in spatial patterns and magnitude of ice production, with notable variations across larger polynyas. Despite simplifications and thereby increased uncertainties in the absolute ice production values, the data set provides valuable insights into the dynamics and variability of Antarctic polynya SIP for the period 1992-2023.


# 2.Work performed and main achievements


## 2.1 Description of the work performed

Antarctic coastal polynyas play a crucial role for sea ice production (SIP), which is closely linked to the formation of dense water (e.g. Barber and Massom, 2007). Various methods have previously been developed to derive the SIP from Earth Observation data combined with atmospheric reanalysis. The most commonly used approach is a heat budget (HB) method, which relates the sea ice growth to heat loss at the ocean-ice-atmosphere interface. The different methods differ mainly by the use of different sea ice parameters, the thin sea ice thickness (SIT) or sea ice concentration (SIC), as well as reanalysis products and the parameterization of heat fluxes (e.g. Tamura et al. 2016,  Macdonal et al. 2023).

Here we use the SIC derived from passive microwave sensors with the wind speed and surface air temperature from ERA5 reanalysis (Hersbach et al., 2023).  The formulation (Eq. 9) of Pease (1987) is used to estimate the heat flux over the ocean at the freezing point. This provides the freezing rate (FR) and associated SIP weighted with the open water fraction (1-SIC). The main assumption is that the SIP corresponds to the ocean-atmosphere heat flux through a constant latent heat of fusion. Moreover, the heat flux through the ice with 100% concentration, the shortwave radiation, the evaporative, and the oceanic heat flux are neglected. 

The selection of the ice concentration product considers on the one hand that a reasonable high spatial resolution is needed to resolve the relatively small scale coastal polynyas, and on the other hand that a long consistent time series is required for climatological applications. For these reasons, we chose an SSM/I-based SIC product, which utilises the 85 GHz channels to provide a rather coarse spatial resolution of 12.5 km at the benefit of a long time series. The 85 GHz SSM/I data has been available since the end of 1991. The specific data product is generated at CERSAT/IFREMER using the ASI algorithm (Kaleschke et al., 2001, Ezrathy et al. 2007). The same method could also be used with the AMSR-E/AMSR-2 sensors with similar results (e.g. MacDonald et al., 2023) at higher resolution (6.25 km for AMSR-E, and  3.125 km for AMSR-2), but only since 2001 with a data gap between AMSR-E and AMSR-2 in 2012. Since the need for a long data set for climatological applications predominates, we choose the specific 85 GHz SSM/I product here. Other SSMI/I SIC products covering an even longer period since 1978 could also be used, but with significantly poorer spatial resolution, which is strongly limiting the observation of smaller polynyas.

We use the wind speed (_ws_) and air temperature (_t2m_) from ERA5 to calculate the heat loss over the ice-free ocean at the freezing point. Daily averages (_Δt _= 1 day) were calculated from hourly surface level data and interpolated on the same 12.5 km polar stereographic grid as the SIC product. The resulting SIP was calculated from the product of 1-SIC and FR(_t2m,ws_) for each grid pixel (_x,y_) and time step _t_.

_SIP(t,x,y) = ( 1 - SIC ) * FR * Δt_

To eliminate unrealistic ice production over the open ocean where the freezing point assumption was not met, we applied an additional open water mask. Finally, a user-friendly NetCDF product was generated by calculating monthly means from the daily SIP (Fig. 1). 

The units of SIP are given in m/month, i.e. the growth of thickness in one month. Due to the permanent advection of the sea ice away from the coast, this thickness is not reached in the polynya, but contributes to the total Antarctic sea ice growth. The polynya area necessary to calculate the total SIP in units of km<sup>3</sup> is defined as the area exceeding 3 m/year SIP following Oshima et al. (2016).

A validation of the SIP product is difficult due to the lack of suitable ground data. In the following we compare the presented SIP product with previous results published in the literature. 

Oshima et al. (2016) and Tamura et al. (2016) calculated the heat flux through thin ice using a method that depends on the polarization ratio (PR) at 37 GHz and 85 GHz to estimate the thin ice thickness (Tamura et al. 2007). Cho et al. (2024) recently questioned the physical foundation of the method because of a limited sensitivity to ice thickness at the used frequencies during tank experiments. However, the satellite-based results of Oshima et al. (2016) and Tamura et al. (2016) look in general plausible and will serve as a basis for a comparison in the following.

The annual SIP average shown in Fig. 2 is very similar to [Fig. 3](https://geoscienceletters.springeropen.com/articles/10.1186/s40562-016-0045-4/figures/3) in Oshima et al. (2016). Both the spatial pattern and the strength of ice production agree very well in most cases, although there are some major differences, such as a stronger SIP of the largest polynyas (Ross and FRIS) in the new product. 

The monthly ice production for selected polynyas is shown in Fig. 3 and can be compared with [Fig. 4](https://agupubs.onlinelibrary.wiley.com/cms/asset/af71bb55-b56b-4bdf-bf26-565cf156b1e0/jgrc21708-fig-0004-m.jpg)  in Tamura et al. (2016). Both the shape and magnitude are very similar with a bimodal structure in many cases. However, comparison of the ice production in units of km<sup>3</sup> is more difficult due to the different polygons that define the area of the polynyas.

An example time series of interannual variability is shown for the Amundsen polynya in Fig. 4. It can be seen that the significance of potential trends depends on the length of the time series and the selected period. Tamura et al. (2016) reported a significant positive trend over the period 1992-2013. However, when the trend is calculated over the period 1992-2023 it is not anymore statistically significant. 

Table 1 provides a summary of the annual cumulative SIP for selected coastal polynyas compared with the values from the literature. Overall there is a broad general consistency of the magnitude and variability of the SIP given that there are potential large differences in the defined polynya area. The largest ice production takes place in the Ross Sea in line with previously published results, although the magnitude exceeds previous estimates.

In summary, we delivered a new SIP data set that is broadly consistent with previous estimates from the same sensor family (SSM/I) and covers a long time period suitable for ocean and climate studies. We emphasise that the absolute values of the SIP estimates have large uncertainties but that the interannual and seasonal variability are useful parameters for various applications (e.g. Tamura et al. 2016). Estimates from other sensors and with other methods differ more (e.g. Lin et al. 2023).



<p id="gdcalert3" ><span style="color: red; font-weight: bold">>>>>>  gd2md-html alert: inline image link here (to images/image3.png). Store image on your image server and adjust path/filename/extension if necessary. </span><br>(<a href="#">Back to top</a>)(<a href="#gdcalert4">Next alert</a>)<br><span style="color: red; font-weight: bold">>>>>> </span></p>


![alt_text](images/image3.png "image_tooltip")


_Fig. 1: Content of the NetCDF SIP product, dimensions, coordinates, variables and attributes._



<p id="gdcalert4" ><span style="color: red; font-weight: bold">>>>>>  gd2md-html alert: inline image link here (to images/image4.png). Store image on your image server and adjust path/filename/extension if necessary. </span><br>(<a href="#">Back to top</a>)(<a href="#gdcalert5">Next alert</a>)<br><span style="color: red; font-weight: bold">>>>>> </span></p>


![alt_text](images/image4.png "image_tooltip")


_Fig 2. Map of annual SIP, averaged over 1992-2023, based on the SSMI ASI ice concentration and ERA5 wind speed and surface air temperature. Some selected polynyas are shown with their corresponding colour-coded polygons (own approximations). The SIP colour scale was designed to match Fig 3 in Oshima et al. (2016) for a direct comparison. _



<p id="gdcalert5" ><span style="color: red; font-weight: bold">>>>>>  gd2md-html alert: inline image link here (to images/image5.png). Store image on your image server and adjust path/filename/extension if necessary. </span><br>(<a href="#">Back to top</a>)(<a href="#gdcalert6">Next alert</a>)<br><span style="color: red; font-weight: bold">>>>>> </span></p>


![alt_text](images/image5.png "image_tooltip")


_Fig 3. Monthly sea ice production for selected polynyas, based on the SSMI ASI ice concentration and ERA5 wind speed and surface air temperature. The solid line is the mean averaged over 1992-2023, the error bar indicates the standard deviation of the interannual changes. _



<p id="gdcalert6" ><span style="color: red; font-weight: bold">>>>>>  gd2md-html alert: inline image link here (to images/image6.png). Store image on your image server and adjust path/filename/extension if necessary. </span><br>(<a href="#">Back to top</a>)(<a href="#gdcalert7">Next alert</a>)<br><span style="color: red; font-weight: bold">>>>>> </span></p>


![alt_text](images/image6.png "image_tooltip")


_Fig. 4. Time series of annual SIP for the Amundsen polynya with two linear trend lines. The trend over the period 1992-2013 is statistically significant (p=0.003) while it is not significant (p=0.3) over the longer period 1992-2023._

_Table 1: Annual cumulative SIP for selected coastal polynyas._


<table>
  <tr>
   <td><strong>Polynya</strong>
   </td>
   <td><strong>Total ice production (km<sup>3</sup>/year) </strong>
   </td>
   <td><strong>Averaged ice production (m/year) </strong>
   </td>
   <td><strong>Total ice production (km<sup>3</sup>/year) </strong>
   </td>
   <td><strong>Averaged ice production (m/year) </strong>
   </td>
  </tr>
  <tr>
   <td>
   </td>
   <td colspan="2" >This product (1992-2023)
   </td>
   <td colspan="2" >Oshima et al. (2016)  \
Tamura et al. (2016), only total
   </td>
  </tr>
  <tr>
   <td>Cape Darnley 
   </td>
   <td>186 ± 15 
   </td>
   <td>8.9 ± 0.7
   </td>
   <td>127 ± 12 \
182 ± 12 
   </td>
   <td>8.2 ± 0.8 	
   </td>
  </tr>
  <tr>
   <td>Mackenzie Bay
   </td>
   <td>54 ± 5
   </td>
   <td>11.3 ± 1.1
   </td>
   <td>57 ± 5 \
89 ± 9 
   </td>
   <td>8.0 ± 0.8 
   </td>
  </tr>
  <tr>
   <td>Terra Nova Bay 
   </td>
   <td>67 ± 7
   </td>
   <td>8.4 ± 0.9
   </td>
   <td>53 ± 5 \
56 ± 9 
   </td>
   <td>8.4 ± 0.8 
   </td>
  </tr>
  <tr>
   <td>Ross Sea 
   </td>
   <td>608 ± 67
   </td>
   <td>8.2 ± 0.9
   </td>
   <td>253 ± 17 \
382 ± 63
   </td>
   <td>7.5 ± 0.5 
   </td>
  </tr>
  <tr>
   <td>Amundsen 
   </td>
   <td>102 ± 15
   </td>
   <td>5.8 ± 0.
   </td>
   <td>83 ± 13  \
123 ± 24
   </td>
   <td>6.6 ± 1.0 
   </td>
  </tr>
  <tr>
   <td>Ronne / Weddell Sea / FRIS 
   </td>
   <td>169 ± 35
   </td>
   <td>5.7 ± 1.2
   </td>
   <td>27 ± 11 \
271 ± 50
   </td>
   <td>4.7 ± 1.9
   </td>
  </tr>
</table>




**References**

Barber, D. G., & Massom, R. A. (2007). Chapter 1 The Role of Sea Ice in Arctic and Antarctic Polynyas. Elsevier Oceanography Series, 1–54. doi:10.1016/s0422-9894(06)74001-6 

K. Cho, K. Naoki, M. Nakayama and T. Tanikawa, "The Relationship Between Microwave Brightness Temperature, Salinity, and Thickness of Sea Ice Acquired With a Tank Experiment," in IEEE Transactions on Geoscience and Remote Sensing, vol. 62, pp. 1-9, 2024, Art no. 4300709, doi: 10.1109/TGRS.2024.3361904.

Ezraty, R., Girard-Ardhuin, F., Piolle, J. F., Kaleschke, L., and Heygster, G.: Arctic and Antarctic sea ice concentration and Arctic sea ice drift estimated from Special Sensor Microwave data, User’s Manuel Version 2.1, CERSAT, 2007. 

Hersbach, H., Bell, B., Berrisford, P., Biavati, G., Horányi, A., Muñoz Sabater, J., Nicolas, J., Peubey, C., Radu, R., Rozum, I., Schepers, D., Simmons, A., Soci, C., Dee, D., Thépaut, J-N. (2023): ERA5 hourly data on single levels from 1940 to present. Copernicus Climate Change Service (C3S) Climate Data Store (CDS), DOI: 10.24381/cds.adbb2d47 (Accessed from January-April 2024)

Kaleschke, L., Lüpkes, C., Vihma, T., Haarpaintner, J., Bochert, A., Hartmann, J., & Heygster, G. (2001). SSM/I Sea Ice Remote Sensing for Mesoscale Ocean-Atmosphere Interaction Analysis. Canadian Journal of Remote Sensing, 27(5), 526–537. [https://doi.org/10.1080/07038992.2001.10854892](https://doi.org/10.1080/07038992.2001.10854892)

Lin, Y., Yang, Q., Shi, Q., Nakayama, Y., & Chen, D. (2023). A volume-conserved approach to estimating sea-ice production in Antarctic polynyas. Geophysical Research Letters, 50, e2022GL101859. https://doi.org/10.1029/2022GL101859

Macdonald, G. J., Ackley, S. F., Mestas-Nuñez, A. M., and Blanco-Cabanillas, A.: Evolution of the dynamics, area, and ice production of the Amundsen Sea Polynya, Antarctica, 2016–2021, The Cryosphere, 17, 457–476, https://doi.org/10.5194/tc-17-457-2023, 2023.

Ohshima, K.I., Nihashi, S. & Iwamoto, K. Global view of sea-ice production in polynyas and its linkage to dense/bottom water formation. Geosci. Lett. 3, 13 (2016). https://doi.org/10.1186/s40562-016-0045-4

Pease, C. H. (1987), The size of wind-driven coastal polynyas, J. Geophys. Res., 92(C7), 7049–7059, doi:10.1029/JC092iC07p07049.

Tamura, T., Ohshima, K. I., Markus, T., Cavalieri, D. J., Nihashi, S., & Hirasawa, N. (2007). Estimation of Thin Ice Thickness and Detection of Fast Ice from SSM/I Data in the Antarctic Ocean. Journal of Atmospheric and Oceanic Technology, 24(10), 1757–1772. doi:10.1175/jtech2113.1 


## 2.3 Open Science

The Python codes to generate the SIP data from SSM/I SIC and ERA5 input data are provided for full transparency and reproducibility of the results. 

ASI SSM/I sea ice concentration data used as input are available at IFREMER/CERSAT ftp://[ftp.ifremer.fr/ifremer/cersat/products/gridded/psi-concentration/](ftp.ifremer.fr/ifremer/cersat/products/gridded/psi-concentration/)

ECMWF ERA5 hourly data on single levels from 1940 to present https://doi.org/10.24381/cds.adbb2d47


# 3. Results


## 3.1 Achieved results

_Results of the project need to be encoded carefully. Results are what is generated _during_ the project implementation. This may include, for example, know-how, innovative solutions, algorithms, proof of feasibility, new business models, policy recommendations, guidelines, prototypes, demonstrators, databases, trained researchers, new infrastructures, networks, etc._

_Please describe your results here below._


## 3.3 Datasets


<table>
  <tr>
   <td>PID
<p>
(type of persistent identifier)
   </td>
   <td>Type of PID
   </td>
   <td>Brief description of the dataset
   </td>
   <td>URL to repository
   </td>
   <td>Comments
   </td>
  </tr>
  <tr>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
  </tr>
  <tr>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
  </tr>
  <tr>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
  </tr>
</table>



## 3.4 Other results

_Other results are “software, workflows, protocols, prototypes and other”._

_For each of these, we need the following information._


<table>
  <tr>
   <td>Type of result
   </td>
   <td>Does the result underpin a publication?
   </td>
   <td>Brief description of the other result
   </td>
   <td>If the result is needed to validate the conclusions of a publication, briefly describe the provisions whereby you intend to make your output available, either in digital or in physical form:
   </td>
   <td>Type of persistent identifier PID
   </td>
   <td>URL to repository landing page for the result service/webpage hosting the result (if available)
   </td>
   <td>Has this result been made available in open access immediately upon deposit?
   </td>
   <td>What licence is the result licensed under?
   </td>
   <td>Linked result
   </td>
  </tr>
  <tr>
   <td><em>software, workflows, protocols, prototypes and other</em>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
  </tr>
  <tr>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
  </tr>
  <tr>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
  </tr>
  <tr>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
  </tr>
  <tr>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
   <td>
   </td>
  </tr>
</table>



# 4. Impact


## 4.1 Contribution to the project objectives

**O1: Reduce the spatial and knowledge gaps in ocean observations around Antarctica.**


    _Sea ice production directly impacts the ocean conditions and circulation on Antarctic shelf seas and in ice shelf cavities. Our gridded product provides sufficient temporal coverage and spatial resolution needed to support regional to global ocean-focused initiatives to study the variability in formation and export of water masses across a variety of scales._


    **O2: Improve critical ice sheet-ocean processes in numerical models.**


    _Sea ice production is relevant for the formation of cold dense waters, which act as a buffer between ice shelves and warm ocean waters. Our new dataset can help numerical models to realistically account for this process._


    **O3: Improve representation of AIS dynamics and integrate this knowledge into ice sheet-climate models. **


    _n/a_


    **O4: Quantify AIS melt sensitivity to climate forcing and reduce the ‘deep uncertainty’ in freshwater flux and SLR projections to 2300. **


    _n/a_


    **O5: Assess how global ocean circulation is impacted by freshwater discharge from the northern and southern ice sheets. **


    _n/a_


    **O6: Assess the ocean impact on key global climate metrics from polar ice sheet melt to 2300 and beyond. **


    _n/a_


    **O7: Deliver free and open data access and contribute to international assessments, climate model development, observing initiatives and policymakers.**


    _Our dataset is free for the community to use and was produced to support modelling and observational initiatives to improve the understanding of Antarctic circumpolar ocean and sea ice processes and to assess their importance for global ocean circulation and climate. _
