"""划国：标题里明说了是哪一门的论文当样本，学一个分类器，给每篇论文定国。raw/pca.npz、corpus.pkl → raw/guo.npz"""
import numpy as np,pandas as pd,json,sys,os,time
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));RAW=sys.argv[1];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/qushu')
from cizu import Finder,words
J=json.load(open(R+'/data/cities.json'));C=J['c'];G=J['guo'];K=len(G);gi={g[0]:i for i,g in enumerate(G)}
d=pd.read_pickle(RAW+'/corpus.pkl');z=np.load(RAW+'/pca.npz');o=np.argsort(z['w']);X=z['z'][o[np.searchsorted(z['w'][o],d.w.values.astype(np.uint64))]]
ADD=dict(gailv='limit theorem;invariance principle;law of large numbers;convergence in distribution;random variables;sums of independent;rate of convergence;weak convergence;almost sure;tail probabilit*;large deviations;random vectors;infinitely divisible;large numbers;independent random variables;probability measures;probability theory',
guocheng='diffusion process;random walk;markov process;branching;queue;queueing;queues;stochastic process;semi markov;first passage;local time;percolation;interacting particle;stochastic equation;stochastic partial differential;brownian;random environment;birth and death;random graph;scaling limit;harmonic function;dirichlet form;markov chain;random trees;excursion;backward stochastic;gaussian processes;stochastic differential',
fenbu='distribution;distributions;moments of;characterization of;characterizations;quantile function;order statistics;gamma distribution;beta distribution;percentage points;noncentral;stochastic ordering;stochastic order;generalized distribution;record values;new family;skew',
tubiao='graphical display;visualization;visualisation;graphs;graphics;plots;chart;statistical graphics;teaching statistics;students;teaching;introductory statistics;statistics course;statistical education;statistics education;classroom;history of statistics;statistical literacy;undergraduate',
chouyang='survey;sampling;census;finite population;population;official statistics;nonresponse;interviewer;respondents;questionnaire;household;mortality;wages;trade;employment;labour;labor;prices;income;agriculture;migration;vital statistics;poverty;cities;industrial;taxation;births;marriage;finance;banking;statistical society;government statistics;crime',
guji='estimation;estimator;estimators;unbiased;minimax;admissibility;admissible;inadmissibility;likelihood;maximum likelihood;asymptotic efficiency;loss function;confidence region;prediction interval;tolerance interval;equivariant;shrinkage;decision theory;model selection;asymptotic expansion;higher order',
jianyan='test;tests;testing;hypothesis;hypotheses;p value;power of;significance;multiple testing;multiple comparison;goodness of fit;sequential;familywise',
beiyesi='bayesian;bayes;prior;posterior;priors',
shiyan='design;designs;experiment;experiments;factorial;blocks;block design;treatment comparisons;latin square;optimal design;orthogonal arrays;row column;blocking;aliased;supersaturated;experimental design',
huigui='regression;linear model;mixed model;random effects;generalized linear;longitudinal;collinearity;count data;binary data;categorical data;contingency tables;variance components;logistic;poisson regression;repeated measures;quantile regression;functional data',
duoyuan='multivariate;principal component;discriminant;cluster;clustering;correspondence analysis;covariance matrix;covariance matrices;canonical;dimension reduction;multidimensional scaling;eigenvalues;wishart;classification;dissimilarity;outliers;latent block;co clustering;directional',
shixu='time series;autoregressive;forecasting;forecast;forecasts;spectral;stationary;arma;arima;garch;volatility;change point;seasonal;kalman;long memory;moving average;state space',
kongjian='spatial;spatio temporal;extremes;extreme value;geostatistical;kriging;environmental;rainfall;climate;ozone;wildlife;species;ecological;air pollution;point process;point pattern;abundance;precipitation;capture recapture;temperature;wind;forest;fisheries',
shengcun='survival;censored;censoring;hazard;hazards;failure time;competing risks;cure;frailty;life table;recurrent events;cox;lifetimes;truncated data;kaplan meier;progression free;landmark',
yixue='clinical trial;clinical trials;randomized trial;meta analysis;patients;diagnostic;dose;phase ii;phase iii;treatment effect;bioequivalence;interim;epidemiologic;epidemiological;biomarker;trial;trials;disease;cancer;placebo;drug;noninferiority;medical;screening',
yinguo='causal;propensity;missing data;instrumental variable;potential outcomes;mediation;confounding;observational studies;multiple imputation;treatment regimes;counterfactual;observational study;incomplete data;nonignorable;measurement error',
feican='nonparametric;rank;robust;kernel;smoothing;spline;local polynomial;density estimation;bandwidth;semiparametric;distribution free;wavelet;median;depth;robustness;curve estimation;influence function;single index',
jisuan='algorithm;algorithms;computing;computation;software;package;monte carlo;simulation;random number;r package;bootstrap;mcmc;stata;sampler;random variates;numerical;program;fortran;sampling algorithm;parallel;importance sampling',
xuexi='learning;high dimensional;lasso;variable selection;support vector;sparse;classification;neural;boosting;penalized;random forest;deep;regularization;prediction;machine learning;kernel methods;networks;community detection;sparsity;gradient;reinforcement',
celiang='item response;factor analysis;test scores;psychometric;latent variable;structural equation;rasch;reliability of;scaling;equating;ability;measurement invariance;personality;factor model;items;latent class;cognitive;latent trait;questionnaires;multitrait',
zhiliang='control chart;control charts;quality;reliability;process capability;acceptance sampling;process monitoring;life testing;accelerated;manufacturing;degradation;maintenance;shewhart;cusum;inspection;repairable;taguchi;tolerance;warranty;software reliability',
yichuan='genetic;gene;genes;linkage;genome;genomic;gene expression;microarray;dna;sequence;association studies;heritability;quantitative trait;pedigree;haplotype;genotype;snp;protein;alleles;inbreeding;crosses;rna;allele;twins;mutation;blood group',
jiliang='panel data;econometric;instrumental variables;cointegration;unit root;simultaneous equations;gmm;demand;exchange rate;asset;stock;monetary;endogenous;sample selection;treatment effects;inflation;business cycle;structural;heteroskedasticity;weak instruments;market;option pricing;risk premium;consumption;macroeconomic')
L=[];own=[]
for r in C:L.append([p for p in r['ph']]);own.append(r['g'])
for k,v in ADD.items():L.append([p.strip() for p in v.split(';')]);own.append(gi[k])
own=np.array(own);F=Finder(L);t0=time.time();N=len(d);nci=len(C);cp=[];S=np.zeros((N,K),np.float32)
ti=d.title.values;ab=d.abstract.values
for i in range(N):
    a=F.find(words(ti[i]))
    for j in a:S[i,own[j]]+=2.5 if j<nci else 1
    if isinstance(ab[i],str):
        b=F.find(words(ab[i]))
        for j in b:S[i,own[j]]+=.35
        a|=b
    cp+=[(i,j) for j in a if j<nci]
cp=np.array(cp,np.int32);print('词',f'{time.time()-t0:.0f}s',len(cp))
s=np.sort(S,1);seed=(s[:,-1]>=1)&(s[:,-1]>=1.6*s[:,-2]);y=S.argmax(1);print('样本',seed.sum(),[(G[i][1],int((y[seed]==i).sum())) for i in range(K)])
from sklearn.linear_model import LogisticRegression
rg=np.random.default_rng(1);I=[]
for k in range(K):
    q=np.nonzero(seed&(y==k))[0];I.append(rg.choice(q,min(len(q),6000),replace=False))
I=np.concatenate(I);w=np.ones(K)
m=LogisticRegression(C=30,max_iter=400);m.fit(X[I]*4,y[I]);Pm=m.predict_proba(X*4).astype(np.float32)
h=rg.choice(np.nonzero(seed)[0],20000,replace=False);print('自检（见过的）',(Pm[h].argmax(1)==y[h]).mean().round(3))
# 分类器给大头，词给一点
T=S/(S.sum(1,keepdims=True)+1);Q=Pm+T*.35;g=Q.argmax(1);qs=np.sort(Q,1);print([(G[i][1],int((g==i).sum())) for i in range(K)],'拿不准',(qs[:,-1]-qs[:,-2]<.1).mean().round(3))
np.savez_compressed(RAW+'/guo.npz',g=g.astype(np.uint8),g2=np.argsort(-Q,1)[:,1].astype(np.uint8),marg=(qs[:,-1]-qs[:,-2]).astype(np.float32),cp=cp,P=Pm.astype(np.float16));print(f'{time.time()-t0:.0f}s')
