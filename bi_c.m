
hold on

load('indshp.mat');
hold on
% 
% for l=1:17
%     x=eval(sprintf('x_%d',l));
%     y=eval(sprintf('y_%d',l));
%     plot(x,y,'color','[0.75,0.75,0.75]','linewidth',0.5);
%     hold on
% end
x=eval(sprintf('X_IND',1));
y=eval(sprintf('Y_IND',1));
plot(x,y,'color','[0,0,0]','linewidth',0.5);
axis([65.25 90.25 4.25 24.25])

xlabel('longitude (deg)');
ylabel('latitude (deg)');
set(gca,'color',[0.7,0.7,0.7]);

lon=65.25:0.1:90.25;
lat=4.25:0.1:24.25;
colorbar;
   
%     fpath = 'E:\Validation of RCMS\bias1';
    set(gca,'color',[0.7,0.7,0.7]);
%     save ('FFbias85','FF_b');
%     saveas(gca, fullfile(fpath, name), 'fig');
% contourf(long1,lati1,canesm_ccmp_b',50,'LineStyle','none');